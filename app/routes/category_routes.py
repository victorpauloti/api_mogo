from flask import Blueprint, jsonify

category_bp = Blueprint('category_bp', __name__, url_prefix='/categories')


# RF: Listar as categorias existentes
@category_bp.route('/')
def get_category():
    return jsonify({"message":"Rota de lista categorias"})

# RF: Criar uma categoria
@category_bp.route('/create_category', methods=['POST'])
def get_category():
    return jsonify({"message":"Rota de criacao de categorias"})

# RF: Deletar uma categoria existentes
@category_bp.route('/delete_category/<int:id_category>', methods=['DELETE'])
def delete_category(id_category):
    return jsonify({"message":f"Rota que deleta categoria com id {id_category}"})

# RF: Atualizar uma categoria existentes
@category_bp.route('/update_category/<int:id_category>', methods=['PUT'])
def update_category(id_category):
    return jsonify({"message":f"Rota que deleta categoria com id {id_category}"})