# Documentação de Testes do Sistema de Gestão de Estoque

## 1. Ferramentas e Ambiente de Teste

### Ferramentas Utilizadas
- **Framework de Backend**: Django com Django REST Framework
- **Framework de Frontend**: React com Vite
- **Banco de Dados**: SQLite (para desenvolvimento)
- **Framework de Testes**: Django Test Framework
- **Ferramenta de Testes Frontend**: React Testing Library (opcional)
- **Ferramenta de Testes API**: Postman ou curl

### Ambiente de Teste
- **Sistema Operacional**: Windows 10/11
- **Python**: 3.9+
- **Node.js**: 16+
- **NPM**: 8+
- **Django**: 4.2.7
- **React**: 19.2.0
- **Navegador**: Chrome, Firefox, Edge

## 2. Casos de Teste

### 2.1 Testes de Autenticação

#### Caso de Teste 1: Login com Sucesso
- **Descrição**: Testar login com credenciais válidas
- **Pré-condições**: Usuário existe no sistema
- **Passos**:
  1. Acessar página de login
  2. Inserir usuário válido
  3. Inserir senha válida
  4. Clicar em "Entrar"
- **Resultado Esperado**: Redirecionamento para dashboard

#### Caso de Teste 2: Login com Credenciais Inválidas
- **Descrição**: Testar login com credenciais inválidas
- **Pré-condições**: Sistema está operando
- **Passos**:
  1. Acessar página de login
  2. Inserir usuário inválido ou senha incorreta
  3. Clicar em "Entrar"
- **Resultado Esperado**: Mensagem de erro exibida

#### Caso de Teste 3: Logout
- **Descrição**: Testar funcionalidade de logout
- **Pré-condições**: Usuário está logado
- **Passos**:
  1. Acessar dashboard
  2. Clicar em "Sair"
- **Resultado Esperado**: Redirecionamento para página de login

### 2.2 Testes de Cadastro de Produtos

#### Caso de Teste 4: Cadastro de Novo Produto
- **Descrição**: Testar cadastro de produto com dados válidos
- **Pré-condições**: Usuário está logado
- **Passos**:
  1. Acessar página de cadastro de produtos
  2. Preencher todos os campos obrigatórios
  3. Clicar em "Cadastrar"
- **Resultado Esperado**: Produto cadastrado com sucesso

#### Caso de Teste 5: Edição de Produto
- **Descrição**: Testar edição de produto existente
- **Pré-condições**: Produto existe no sistema
- **Passos**:
  1. Acessar lista de produtos
  2. Clicar em "Editar" para um produto
  3. Modificar campos
  4. Clicar em "Atualizar"
- **Resultado Esperado**: Produto atualizado com sucesso

#### Caso de Teste 6: Exclusão de Produto
- **Descrição**: Testar exclusão de produto
- **Pré-condições**: Produto existe no sistema
- **Passos**:
  1. Acessar lista de produtos
  2. Clicar em "Excluir" para um produto
  3. Confirmar exclusão
- **Resultado Esperado**: Produto excluído com sucesso

#### Caso de Teste 7: Busca de Produtos
- **Descrição**: Testar funcionalidade de busca
- **Pré-condições**: Existem produtos cadastrados
- **Passos**:
  1. Acessar página de produtos
  2. Digitar termo de busca
  3. Pressionar Enter
- **Resultado Esperado**: Lista filtrada com produtos correspondentes

### 2.3 Testes de Gestão de Estoque

#### Caso de Teste 8: Movimentação de Entrada
- **Descrição**: Testar registro de entrada de produtos
- **Pré-condições**: Produto existe no sistema
- **Passos**:
  1. Acessar página de gestão de estoque
  2. Selecionar produto
  3. Escolher tipo "Entrada"
  4. Informar quantidade e responsável
  5. Clicar em "Registrar"
- **Resultado Esperado**: Estoque atualizado, movimento registrado

#### Caso de Teste 9: Movimentação de Saída
- **Descrição**: Testar registro de saída de produtos
- **Pré-condições**: Produto tem estoque disponível
- **Passos**:
  1. Acessar página de gestão de estoque
  2. Selecionar produto
  3. Escolher tipo "Saída"
  4. Informar quantidade e responsável
  5. Clicar em "Registrar"
- **Resultado Esperado**: Estoque atualizado, movimento registrado

#### Caso de Teste 10: Saída com Estoque Insuficiente
- **Descrição**: Testar tentativa de saída com estoque insuficiente
- **Pré-condições**: Produto tem estoque menor que quantidade solicitada
- **Passos**:
  1. Acessar página de gestão de estoque
  2. Selecionar produto
  3. Escolher tipo "Saída"
  4. Informar quantidade maior que estoque disponível
  5. Clicar em "Registrar"
- **Resultado Esperado**: Mensagem de erro exibida, estoque não alterado

### 2.4 Testes de Alertas de Estoque

#### Caso de Teste 11: Alerta de Estoque Baixo
- **Descrição**: Testar geração de alerta quando estoque fica abaixo do mínimo
- **Pré-condições**: Produto tem estoque mínimo configurado
- **Passos**:
  1. Realizar movimentação que deixe estoque abaixo do mínimo
  2. Verificar se alerta é gerado
- **Resultado Esperado**: Alerta de estoque baixo é exibido

#### Caso de Teste 12: Alerta de Esgotamento
- **Descrição**: Testar geração de alerta quando produto esgota
- **Pré-condições**: Produto tem estoque mínimo > 0
- **Passos**:
  1. Realizar movimentação que esgote o produto
  2. Verificar se alerta é gerado
- **Resultado Esperado**: Alerta de esgotamento é exibido

### 2.5 Testes de Interface e Usabilidade

#### Caso de Teste 13: Responsividade
- **Descrição**: Testar interface em diferentes tamanhos de tela
- **Pré-condições**: Sistema está operando
- **Passos**:
  1. Acessar sistema em diferentes resoluções
  2. Verificar se elementos se adaptam
- **Resultado Esperado**: Interface responsiva em todos os tamanhos

#### Caso de Teste 14: Validação de Formulários
- **Descrição**: Testar validação de campos obrigatórios
- **Pré-condições**: Formulários estão acessíveis
- **Passos**:
  1. Tentar enviar formulários com campos vazios
  2. Verificar mensagens de validação
- **Resultado Esperado**: Mensagens de erro claras e campos destacados

## 3. Procedimentos de Teste

### 3.1 Execução de Testes Backend
```bash
# Navegar para diretório do backend
cd back

# Criar e migrar banco de dados
python manage.py makemigrations
python manage.py migrate

# Rodar testes
python manage.py test
```

### 3.2 Execução de Testes Frontend
```bash
# Navegar para diretório do frontend
cd front

# Instalar dependências
npm install

# Rodar testes (se configurado)
npm test
```

### 3.3 Testes Manuais
1. Acessar a aplicação no navegador
2. Realizar fluxos de usuário manualmente
3. Verificar se todos os requisitos funcionais são atendidos
4. Documentar quaisquer problemas encontrados

## 4. Critérios de Aceite

- Todos os casos de teste devem passar com sucesso
- A interface deve ser responsiva e intuitiva
- O sistema deve lidar com erros de forma amigável
- As funcionalidades de alerta devem funcionar corretamente
- O histórico de movimentações deve ser mantido consistentemente

## 5. Relatórios de Teste

- Registrar todos os testes executados
- Documentar falhas e bugs encontrados
- Incluir screenshots quando necessário
- Priorizar correção de problemas críticos
- Realizar testes regressivos após correções