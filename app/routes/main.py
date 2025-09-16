# blueprint = responsavel orgarniza as rotas
# jsonify = responsalve transformar os dicionarios python e json para html entender
from flask import Blueprint, jsonify, request
from app.models.user import LoginPayload
from pydantic import ValidationError

main_bp = Blueprint('main_bp', __name__)

# RF: O sistema deve permitir que o um usuario se autentique para obter um token
@main_bp.route('/login', methods=['POST'])
def login():
    try:
        raw_data = request.get_json()
        user_data = LoginPayload(**raw_data)

    except ValidationError as e:
        return jsonify({"error":  e.errors()}), 400
    except Exception as e:
        return jsonify({"message":"Erro durante a requisicao do dados"}), 500
    
    if user_data.username == 'admin' and user_data.password == '123':
        return jsonify({"message": "Login bem sucedido! "})
    else:
        return jsonify({"message": "Credenciais invalidadas!"})
        #return jsonify({"message": f"Realizar login {user_data.model_dump_json()}"}) # garante o dic em json

# RF: O Sistema deve permitir listagem de todos os produtos
@main_bp.route('/products', methods=['GET'])
def get_products():
    return jsonify({"message":"Rota de lista produtos"})

# RF: O sistema deve permitir a criaçao de um novo produto
@main_bp.route('/products', methods=['POST'])
def create_product():
    return jsonify({"message":"Rota de criacao de produtos"})

# RF: O sistema deve permitir a visualizacao dos detalhes de um unico produto
@main_bp.route('/product/<int:product_id>', methods=['GET'])
def get_product_by_id(product_id):
    return jsonify({"message":f"Rota de visualização detalhada do id produto {product_id}"})

# RF: O sistema deve permitir a atualizacao de um unico produto e produto existente
@main_bp.route('/product/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    return jsonify({"message":f"Rota de atualizacao do id produto {product_id}"})

# RF: O sistema deve permitir a delecao de um unico produto e produto existente
@main_bp.route('/product/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    return jsonify({"message":f"Rota de deleção do id produto {product_id}"})

# RF: O sistema deve permitir a importacao de vendas atraves de um arquivo
@main_bp.route('/sales/upload', methods=['POST'])
def uplod_sales(product_id):
    return jsonify({"message":f"Rota de upload de arquivo de vendas"})


@main_bp.route('/')
def index():
    return jsonify({"message":"Bem Vindo ao Sistema"})

