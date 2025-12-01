# Sistema de Gestão de Estoque - SAEP

Um sistema completo para gestão de estoque desenvolvido com Django (backend) e React (frontend) com Tailwind CSS.

## 🚀 Funcionalidades

- **Autenticação de usuários** com sistema de login/logout
- **Cadastro de produtos** com CRUD completo
- **Gestão de estoque** com movimentações de entrada e saída
- **Alertas automáticos** quando estoque fica abaixo do mínimo
- **Histórico completo** de todas as movimentações
- **Interface responsiva** com design moderno
- **Busca e filtragem** de produtos

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python 3.9+**
- **Django 4.2.7** - Framework web
- **Django REST Framework** - API REST
- **SQLite** - Banco de dados (para produção, usar PostgreSQL/MySQL)
- **JWT** - Autenticação

### Frontend
- **React 19.2.0** - Biblioteca JavaScript
- **Vite** - Build tool
- **Tailwind CSS** - Framework CSS
- **React Router** - Navegação
- **Axios** - Client HTTP
- **React Hot Toast** - Notificações

## 📦 Instalação

### Pré-requisitos
- Python 3.9+
- Node.js 16+
- npm ou yarn

### Backend

1. Navegue até a pasta `back`:
```bash
cd back
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
```

3. Ative o ambiente virtual:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

5. Execute o script para popular o banco de dados:
```bash
python populate_db.py
```

6. Inicie o servidor Django:
```bash
python manage.py runserver
```

O backend estará disponível em: `http://localhost:8000`

### Frontend

1. Navegue até a pasta `front`:
```bash
cd front
```

2. Instale as dependências:
```bash
npm install
```

3. Inicie o servidor de desenvolvimento:
```bash
npm run dev
```

O frontend estará disponível em: `http://localhost:3000`

## 🔐 Dados de Acesso

Após executar o script de população, os seguintes usuários estarão disponíveis:

| Usuário | Senha | Papel |
|---------|-------|-------|
| admin | admin123 | Administrador |
| almoxarifado | almoxarifado123 | Usuário do almoxarifado |

## 📊 Estrutura do Banco de Dados

### Tabelas Principais

1. **Users** - Usuários do sistema
2. **Products** - Produtos cadastrados
3. **InventoryMovements** - Movimentações de estoque
4. **StockAlerts** - Alertas de estoque

### Relacionamentos

- `Product` tem múltiplos `InventoryMovements`
- `Product` tem múltiplos `StockAlerts`
- `InventoryMovement` referencia um `Product`

## 🎯 Endpoints da API

### Autenticação
- `POST /api/auth/token/` - Obter token JWT
- `POST /api/auth/token/refresh/` - Refresh token

### Produtos
- `GET /api/products/` - Listar todos os produtos
- `POST /api/products/` - Criar novo produto
- `GET /api/products/{id}/` - Obter produto específico
- `PUT /api/products/{id}/` - Atualizar produto
- `DELETE /api/products/{id}/` - Excluir produto

### Movimentações
- `GET /api/movements/` - Listar todas as movimentações
- `POST /api/movements/` - Criar nova movimentação

### Alertas
- `GET /api/alerts/` - Listar todos os alertas
- `POST /api/alerts/{id}/resolve/` - Resolver alerta

## 🧪 Testes

### Backend
```bash
cd back
python manage.py test
```

### Frontend
```bash
cd front
npm test
```

## 📱 Interface do Sistema

### Tela de Login
- Autenticação segura com JWT
- Redirecionamento automático após login

### Dashboard Principal
- Visão geral do sistema
- Navegação para outros módulos
- Logout seguro

### Cadastro de Produtos
- Listagem completa de produtos
- Busca e filtragem
- CRUD completo (Criar, Ler, Atualizar, Excluir)
- Validação de dados

### Gestão de Estoque
- Movimentações de entrada e saída
- Cálculo automático de estoque
- Alertas automáticos
- Histórico completo

## 🔧 Configuração

### Variáveis de Ambiente

Crie um arquivo `.env` na pasta `back`:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### CORS

Para desenvolvimento, o CORS está configurado para:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

## 🚀 Deploy

### Backend
1. Configure as variáveis de ambiente
2. Use um servidor WSGI como Gunicorn
3. Configure um proxy reverso como Nginx
4. Use um banco de dados PostgreSQL em produção

### Frontend
1. Build do projeto:
```bash
npm run build
```
2. Servir os arquivos estáticos com um servidor web

## 📈 Próximos Passos

- [ ] Adicionar relatórios e gráficos
- [ ] Implementar notificações por email
- [ ] Adicionar múltiplos armazéns
- [ ] Implementar sistema de auditoria
- [ ] Adicionar exportação de dados

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie sua feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 📞 Suporte

Para suporte, por favor entre em contato através dos canais disponíveis no projeto.

---

**Desenvolvido com ❤️ para o Sistema de Gestão de Estoque SAEP**