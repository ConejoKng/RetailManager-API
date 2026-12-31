from flask import Blueprint, request, jsonify
from Services.ServiceProduto import listProduto as listar_produto
from Services.ServiceProduto import addProduto as adicionar_produto
from Services.ServiceProduto import delProduto as deletar_produto
from Services.ServiceProduto import alt_produto as Alterar_produto
from Globais.globais import urlPrefix

produtoList = Blueprint("produto/listar", __name__)
produtoAdd = Blueprint("produto/adicionar", __name__)
produtoDel = Blueprint("produto/delete", __name__)
produtoAlt = Blueprint("produto/alterar", __name__)

@produtoList.route("/produto/listar", methods=["GET"])
def rota_produtoListar():
    return listar_produto()

@produtoAdd.route("/produto/adicionar", methods=["POST"])
def rota_produtoAdd():
    json = request.get_json()
    return adicionar_produto(json)

@produtoDel.route("/produto/delete", methods=["DELETE"])
def rota_produtoDel():
    json = request.get_json()
    return deletar_produto(json)

@produtoAlt.route("/produto/alterar", methods=["PUT"])
def rota_produtoAlt():
    json = request.get_json()
    return Alterar_produto(json)