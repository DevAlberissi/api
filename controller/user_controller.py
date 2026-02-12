from flask import Blueprint, request, jsonify
from service.user_service import (criar_user, listar_user, buscar_user, deletar_user)

controller = Blueprint('controller', __name__)

@controller.route('/users', methods=['POST'])
def create_user():
    user = criar_user(request.json)
    return jsonify(user), 201

@controller.route('/users', methods=['GET'])
def list_users():
    users = listar_user()
    return jsonify(users), 200

@controller.route('/users/<cpf>', methods=['GET'])
def get_user(cpf):
    user = buscar_user(cpf)
    if user:
        return jsonify(user), 200  
    
@controller.route('/users/<cpf>', methods=['DELETE'])
def delete_user(cpf):
    if deletar_user(cpf):
        return jsonify (f'Seu usuário com CPF {cpf} foi excluido com sucesso'), 200
