# Project: pinkred-aiops
# Author: Redha Ferdi | Brand: pinkred
# Copyright: 2026 Redha Ferdi
# GitHub: https://github.com/redha-ferdi

"""Loopback-only demonstration UI. No external dependencies or persistence."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from .classifier import Classifier, load_dataset, evaluate
from .retrieval import BM25Index, load_knowledge
from .local_llm import generate
from .hybrid import retrieve

ROOT=Path(__file__).resolve().parents[1]
WEB=Path(__file__).with_name("web")
class Service:
    def __init__(self):
        self.model=Classifier(load_dataset(ROOT/"examples/train.json"))
        self.index=BM25Index(load_knowledge(ROOT/"knowledge/runbooks.json"))
        self.evaluation=evaluate(self.model,load_dataset(ROOT/"examples/eval.json",True))
    def info(self):
        return {"training_count":sum(self.model.documents.values()),"documents":len(self.index.docs),
                "evaluation":self.evaluation,"categories":sorted(self.model.documents)}
    def analyze(self,payload):
        if not isinstance(payload,dict) or not set(payload)<= {"text","mode","ollama_model","embedding_model"}:
            raise ValueError("Invalid request")
        text=payload.get("text");mode=payload.get("mode","triage");model=payload.get("ollama_model")
        if not isinstance(text,str) or not 1<=len(text.strip())<=2000 or len(text)>2000:
            raise ValueError("Saisir 1 à 2000 caractères.")
        if mode not in ("triage","classify","ask"):raise ValueError("Mode inconnu.")
        if model is not None and (not isinstance(model,str) or not model.strip() or len(model)>101):
            raise ValueError("Nom du modèle invalide.")
        embedding=payload.get("embedding_model")
        if embedding is not None and (not isinstance(embedding,str) or not embedding.strip() or len(embedding)>101):raise ValueError("Nom du modèle embeddings invalide.")
        result={"brand":"pinkred","author":"Redha Ferdi","mode":mode,"review_required":True,"actions_executed":False}
        if mode!="ask":result["classification"]=self.model.predict(text)
        if mode!="classify":
            knowledge=retrieve(text,self.index.docs,embedding) if embedding else self.index.answer(text)
            if model and knowledge["found"]:
                try:
                    knowledge["generation"]=generate(text,knowledge["sources"],model)
                    knowledge["mode"]="rag_local"
                except (ValueError,OSError) as exc:
                    knowledge["generation_error"]="Génération locale indisponible ou sortie non valide. Extraits BM25 conservés."
            elif model:
                knowledge["generation_error"]="Aucune source pertinente : génération refusée."
            result["knowledge"]=knowledge
        return result

def make_server(port=8766):
    service=Service()
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass  # No ticket content or access log.
        def allowed_host(self):
            return self.headers.get("Host") in {f"127.0.0.1:{self.server.server_port}",
                                                f"localhost:{self.server.server_port}"}
        def send_bytes(self,status,body,mime):
            self.send_response(status);self.send_header("Content-Type",mime)
            self.send_header("Content-Length",str(len(body)));self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff");self.send_header("Referrer-Policy","no-referrer")
            self.send_header("Content-Security-Policy","default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
            self.end_headers();self.wfile.write(body)
        def json(self,status,obj):
            self.send_bytes(status,json.dumps(obj,ensure_ascii=False,allow_nan=False).encode(),"application/json; charset=utf-8")
        def do_GET(self):
            if not self.allowed_host():return self.json(403,{"error":"Host refusé."})
            files={"/":("index.html","text/html; charset=utf-8"),"/app.js":("app.js","text/javascript; charset=utf-8"),"/style.css":("style.css","text/css; charset=utf-8"),"/pinkred.webp":("pinkred.webp","image/webp")}
            if self.path=="/api/info":return self.json(200,service.info())
            if self.path in files:
                name,mime=files[self.path];return self.send_bytes(200,(WEB/name).read_bytes(),mime)
            return self.json(404,{"error":"Route inconnue."})
        def do_POST(self):
            origin=self.headers.get("Origin")
            if (not self.allowed_host() or self.headers.get("X-Local-Client")!="ai-projects"
                or origin not in (None,"http://"+self.headers.get("Host",""))):
                return self.json(403,{"error":"Requête locale refusée."})
            if self.path!="/api/analyze":return self.json(404,{"error":"Route inconnue."})
            if self.headers.get_content_type()!="application/json":return self.json(415,{"error":"JSON requis."})
            try:
                size=int(self.headers.get("Content-Length","0"))
                if not 1<=size<=16000:raise ValueError("Taille de requête invalide.")
                payload=json.loads(self.rfile.read(size))
                self.json(200,service.analyze(payload))
            except (ValueError,TypeError) as exc:self.json(400,{"error":"Entrée invalide : "+str(exc)[:160]})
    return ThreadingHTTPServer(("127.0.0.1",port),Handler)

def main():
    parser=argparse.ArgumentParser(description="pinkred AIOps — interface locale")
    parser.add_argument("--port",type=int,default=8766)
    args=parser.parse_args()
    with make_server(args.port) as server:
        print(f"pinkred AIOps : http://127.0.0.1:{server.server_port} (Ctrl+C pour quitter)")
        try:server.serve_forever()
        except KeyboardInterrupt:pass

if __name__=="__main__":main()
