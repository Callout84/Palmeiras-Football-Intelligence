"""Servidor local de leitura. Nenhum upload ou rota de escrita."""
from pathlib import Path
from functools import lru_cache
from datetime import date
import json
from flask import Flask, jsonify, request, send_from_directory
from werkzeug.exceptions import HTTPException

BASE = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=None)
app.config.update(DEBUG=False, TRUSTED_HOSTS=['localhost','127.0.0.1','[::1]'])
app.json.ensure_ascii = False

def validate(data):
    if not isinstance(data,dict) or not isinstance(data.get('j'),list):
        raise ValueError('Formato')
    ids = set()
    for row in data['j']:
        if not isinstance(row,dict) or type(row.get('id')) is not int or row['id'] in ids:
            raise ValueError('ID')
        ids.add(row['id'])
        if date.fromisoformat(row['data']).isoformat()!=row['data'] or row['mando'] not in ('Mandante','Visitante'):
            raise ValueError('Data ou mando')
        gf,gs = row['gols_marcados'],row['gols_sofridos']
        if not all(type(v) is int and v>=0 for v in (gf,gs)) or row['pontos']!=(3 if gf>gs else 1 if gf==gs else 0):
            raise ValueError('Placar')
        if not isinstance(row['adversario'],str) or not row['adversario'].strip():
            raise ValueError('Adversário')
    for k in ('c','g'):
        if any(x['partida_id'] not in ids for x in data.get(k,[])):
            raise ValueError('Evento')
    json.dumps(data,allow_nan=False)
    return data

@lru_cache(maxsize=1)
def read_version(path,modified,size):
    if size>20*1024*1024:
        raise ValueError('Tamanho')
    return validate(json.loads(path.read_text(encoding='utf-8-sig')))

def load():
    path=BASE/'dados.json'
    info=path.stat()
    return read_version(path,info.st_mtime_ns,info.st_size)

@app.after_request
def headers(response):
    response.headers.update({'X-Content-Type-Options':'nosniff','Cache-Control':'no-store',
        'Referrer-Policy':'no-referrer','X-Frame-Options':'DENY'})
    return response

@app.errorhandler(HTTPException)
def http_error(exc):
    response=exc.get_response()
    response.data=app.json.dumps({'erro':exc.name})
    response.content_type='application/json'
    return response

@app.get('/')
def index():
    return send_from_directory(BASE,'index.html')

@app.get('/api/v1/dados')
@app.get('/api/v1/partidas')
def query():
    args=request.args
    full=request.path.endswith('/dados')
    if (full and args) or any(k not in ('ano','mando') or len(args.getlist(k))!=1 for k in args):
        return jsonify(erro='Parâmetros inválidos ou repetidos.'),400
    year,side=args.get('ano'),args.get('mando')
    if (year is not None and (len(year)!=4 or not year.isascii() or not year.isdigit() or year=='0000')) or side not in (None,'Mandante','Visitante'):
        return jsonify(erro='Ano ou mando inválido.'),400
    try:
        data=load()
    except (OSError,ValueError,KeyError,TypeError,RecursionError):
        return jsonify(erro='Base local ausente ou inválida.'),503
    if full:
        return jsonify(data)
    return jsonify([r for r in data['j'] if (not year or r['data'][:4]==year) and (not side or side==r['mando'])])

if __name__=='__main__':
    app.run(host='127.0.0.1',port=5000,debug=False,use_reloader=False)
