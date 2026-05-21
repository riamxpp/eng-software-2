from pymongo import MongoClient

# Conecta ao MongoDB usando as credenciais criadas no Passo 3
uri = "mongodb://usuario_app:senha_segura_123@localhost:27017/AtividadesProj"
client = MongoClient(uri)
db = client['AtividadesProj']
projetos_col = db['projetos']

def criar_atividade(projeto_id, nova_atividade):
    """ a. Create: Inserir uma nova atividade em algum projeto existente """
    projetos_col.update_one(
        {"_id": projeto_id},
        {"$push": {"atividades": nova_atividade}}
    )
    print(f"Atividade inserida no projeto {projeto_id}.")

def listar_projetos_e_atividades():
    """ b. Read: Listar todos os projetos e, para cada projeto, listar suas atividades """
    projetos = projetos_col.find()
    for proj in projetos:
        print(f"\nProjeto: {proj['nome']} (Líder ID: {proj['lider_id']})")
        print("Atividades:")
        for atv in proj.get('atividades', []):
            print(f"  - [{atv['status']}] {atv['titulo']} (Resp: {atv['responsavel_id']})")

def atualizar_lider_projeto(projeto_id, novo_lider_id):
    """ c. Update: Atualizar o líder de um projeto específico """
    projetos_col.update_one(
        {"_id": projeto_id},
        {"$set": {"lider_id": novo_lider_id}}
    )
    print(f"Líder do projeto {projeto_id} atualizado para {novo_lider_id}.")

def remover_atividade(projeto_id, id_atividade_remover):
    """ d. Delete: Remover uma atividade de um projeto """
    projetos_col.update_one(
        {"_id": projeto_id},
        {"$pull": {"atividades": {"id_atividade": id_atividade_remover}}}
    )
    print(f"Atividade {id_atividade_remover} removida do projeto {projeto_id}.")


# --- Executando os testes do CRUD ---
if __name__ == "__main__":
    print("--- 1. Listagem Inicial ---")
    listar_projetos_e_atividades()

    print("\n--- 2. Inserindo nova atividade no Projeto 101 ---")
    nova_atv = {"id_atividade": 6, "titulo": "Testes de Integração", "status": "Pendente", "responsavel_id": 1}
    criar_atividade(101, nova_atv)

    print("\n--- 3. Atualizando Líder do Projeto 102 ---")
    atualizar_lider_projeto(102, 3)

    print("\n--- 4. Removendo a atividade 4 do Projeto 103 ---")
    remover_atividade(103, 4)

    print("\n--- 5. Listagem Final (Após Alterações) ---")
    listar_projetos_e_atividades()