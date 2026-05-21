// Define o banco de dados
db = db.getSiblingDB('AtividadesProj');

// Passo 3: Criação de usuário para a aplicação
db.createUser({
  user: 'usuario_app',
  pwd: 'senha_segura_123',
  roles: [{ role: 'readWrite', db: 'AtividadesProj' }]
});

// Passo 4: Esquema e inserção de pelo menos 3 documentos em cada coleção principal

// Coleção 1: Empregados
db.empregados.insertMany([
  { _id: 1, nome: "Alice Silva", cargo: "Desenvolvedora Backend" },
  { _id: 2, nome: "Bruno Costa", cargo: "Desenvolvedor Frontend" },
  { _id: 3, nome: "Carla Mendes", cargo: "Gerente de Projetos" }
]);

// Coleção 2: Projetos (com atividades embutidas)
db.projetos.insertMany([
  {
    _id: 101,
    nome: "App de Entregas",
    lider_id: 3,
    atividades: [
      { id_atividade: 1, titulo: "Criar API de Login", status: "Concluído", responsavel_id: 1 },
      { id_atividade: 2, titulo: "Desenhar Tela Inicial", status: "Em andamento", responsavel_id: 2 }
    ]
  },
  {
    _id: 102,
    nome: "Sistema Interno RH",
    lider_id: 1,
    atividades: [
      { id_atividade: 3, titulo: "Modelagem do Banco", status: "Pendente", responsavel_id: 1 }
    ]
  },
  {
    _id: 103,
    nome: "Website Institucional",
    lider_id: 2,
    atividades: [
      { id_atividade: 4, titulo: "Otimizar SEO", status: "Em andamento", responsavel_id: 2 },
      { id_atividade: 5, titulo: "Configurar Servidor", status: "Pendente", responsavel_id: 1 }
    ]
  }
]);

print('Banco AtividadesProj inicializado com sucesso!');