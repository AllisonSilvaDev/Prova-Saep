# Requisitos de Infraestrutura do Sistema de Gestão de Estoque

## 1. Requisitos de Infraestrutura

### 1.1 SGBD (Sistema Gerenciador de Banco de Dados)
- **SGBD Utilizado**: SQLite
- **Versão**: 3.35.0 ou superior
- **Justificativa**: SQLite é escolhido para desenvolvimento e produção devido à sua simplicidade, portabilidade e baixa configuração. Para ambientes de produção com alta demanda, recomenda-se migrar para PostgreSQL ou MySQL.

### 1.2 Linguagem de Programação e Versão
- **Backend**: Python
- **Versão**: 3.9 ou superior
- **Framework**: Django 4.2.7
- **Justificativa**: Django oferece um framework robusto, seguro e com muitas funcionalidades prontas para desenvolvimento web rápido.

- **Frontend**: JavaScript
- **Versão**: ES2020 ou superior
- **Framework**: React 19.2.0
- **Ferramenta de Build**: Vite 7.2.4
- **Justificativa**: React oferece componentes reutilizáveis e um ecossistema rico. Vite proporciona builds rápidos e desenvolvimento ágil.

### 1.3 Sistema Operacional
- **Desenvolvimento**: Windows 10/11, macOS, Linux
- **Produção**: Linux (Ubuntu 20.04 LTS ou superior recomendado)
- **Versão**: Qualquer versão moderna com suporte a Python 3.9+ e Node.js 16+
- **Justificativa**: Linux oferece maior estabilidade, segurança e desempenho para ambientes de produção.

## 2. Dependências e Pacotes

### 2.1 Backend (Python)
```txt
Django==4.2.7
djangorestframework==3.14.0
django-cors-headers==4.3.1
djangorestframework-simplejwt==5.3.0
python-decouple==3.8
setuptools>=65.5.1
```

### 2.2 Frontend (Node.js/NPM)
```txt
"react": "^19.2.0",
"react-dom": "^19.2.0",
"react-router-dom": "^6.20.1",
"axios": "^1.6.2",
"react-hook-form": "^7.48.2",
"react-hot-toast": "^2.4.1",
"tailwindcss": "^3.3.6",
"autoprefixer": "^10.4.16",
"postcss": "^8.4.32"
```

## 3. Configuração do Ambiente

### 3.1 Backend
1. **Instalar Python 3.9+**
2. **Criar ambiente virtual**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate     # Windows
   ```
3. **Instalar dependências**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configurar banco de dados**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. **Criar superusuário**:
   ```bash
   python manage.py createsuperuser
   ```

### 3.2 Frontend
1. **Instalar Node.js 16+**
2. **Instalar dependências**:
   ```bash
   npm install
   ```
3. **Configurar Tailwind CSS**:
   ```bash
   npx tailwindcss init -p
   ```

## 4. Configuração de Servidores

### 4.1 Servidor de Desenvolvimento
- **Backend**: Django Development Server
  ```bash
  python manage.py runserver
  ```
- **Frontend**: Vite Dev Server
  ```bash
  npm run dev
  ```

### 4.2 Servidor de Produção
- **Backend**: Gunicorn + Nginx
  ```bash
  pip install gunicorn
  gunicorn inventory_system.wsgi:application
  ```
- **Frontend**: Build estático + Nginx/Apache
  ```bash
  npm run build
  ```

## 5. Configuração de Banco de Dados

### 5.1 SQLite (Padrão)
- **Arquivo**: `db.sqlite3`
- **Configuração**: Pronto para uso, sem configuração adicional necessária
- **Limitações**: Não recomendado para produção com alta concorrência

### 5.2 PostgreSQL (Produção)
- **Versão**: 13 ou superior
- **Configuração**:
  ```python
  # settings.py
  DATABASES = {
      'default': {
          'ENGINE': 'django.db.backends.postgresql',
          'NAME': 'saep_db',
          'USER': 'saep_user',
          'PASSWORD': 'secure_password',
          'HOST': 'localhost',
          'PORT': '5432',
      }
  }
  ```

### 5.3 MySQL (Alternativa)
- **Versão**: 8.0 ou superior
- **Configuração**:
  ```python
  # settings.py
  DATABASES = {
      'default': {
          'ENGINE': 'django.db.backends.mysql',
          'NAME': 'saep_db',
          'USER': 'saep_user',
          'PASSWORD': 'secure_password',
          'HOST': 'localhost',
          'PORT': '3306',
      }
  }
  ```

## 6. Configuração de Segurança

### 6.1 Variáveis de Ambiente
- Criar arquivo `.env` na raiz do projeto backend:
  ```env
  SECRET_KEY=your-secret-key-here
  DEBUG=False
  ALLOWED_HOSTS=localhost,127.0.0.1,your-domain.com
  ```

### 6.2 Configuração CORS
- **Origens permitidas**: 
  ```python
  CORS_ALLOWED_ORIGINS = [
      "http://localhost:3000",
      "http://127.0.0.1:3000",
      "https://your-domain.com"
  ]
  ```

### 6.3 Configuração JWT
- **Segurança**: Tokens com expiração de 60 minutos
- **Algoritmo**: HS256
- **Chave secreta**: Variável de ambiente

## 7. Requisitos de Hardware (Recomendados)

### 7.1 Ambiente de Desenvolvimento
- **CPU**: Dual-core 2.0 GHz
- **RAM**: 8 GB
- **Armazenamento**: 50 GB SSD
- **Rede**: Conexão de internet estável

### 7.2 Ambiente de Produção
- **CPU**: Quad-core 2.5 GHz ou superior
- **RAM**: 16 GB ou superior
- **Armazenamento**: 100 GB SSD ou superior
- **Rede**: Conexão de banda larga estável

## 8. Requisitos de Software Adicionais

### 8.1 Ferramentas de Desenvolvimento
- **IDE**: Visual Studio Code, PyCharm, ou similar
- **Controle de Versão**: Git
- **Navegador**: Chrome, Firefox, Edge (últimas versões)
- **Ferramentas de API**: Postman, Insomnia

### 8.2 Ferramentas de Monitoramento
- **Logs**: Django logging
- **Monitoramento**: Opcional - Sentry, New Relic
- **Backup**: Configuração automática de backup do banco de dados

## 9. Configuração de Deploy

### 9.1 Docker (Opcional)
```dockerfile
# Exemplo de Dockerfile para backend
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["gunicorn", "inventory_system.wsgi:application"]
```

### 9.2 Docker Compose
```yaml
version: '3.8'
services:
  db:
    image: postgres:13
    environment:
      POSTGRES_DB: saep_db
      POSTGRES_USER: saep_user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  web:
    build: ./back
    command: python manage.py runserver 0.0.0.0:8000
    volumes:
      - ./back:/app
    ports:
      - "8000:8000"
    depends_on:
      - db

  frontend:
    build: ./front
    ports:
      - "3000:3000"
    volumes:
      - ./front:/app
      - /app/node_modules
    depends_on:
      - web

volumes:
  postgres_data:
```

## 10. Manutenção e Atualizações

### 10.1 Atualizações de Dependências
- **Backend**: Verificar atualizações mensalmente
  ```bash
  pip list --outdated
  pip upgrade package-name
  ```
- **Frontend**: Verificar atualizações mensalmente
  ```bash
  npm outdated
  npm update
  ```

### 10.2 Backup de Banco de Dados
- **Frequência**: Diária
- **Retenção**: 30 dias
- **Script de exemplo**:
  ```bash
  # backup_db.sh
  pg_dump saep_db > backup_$(date +%Y%m%d).sql
  ```

### 10.3 Monitoramento de Desempenho
- **Métricas**: Uso de CPU, memória, tempo de resposta
- **Alertas**: Configurar alertas para uso excessivo de recursos
- **Otimização**: Revisão periódica de consultas lentas

## 11. Escalabilidade

### 11.1 Horizontal
- **Load Balancer**: Nginx ou HAProxy
- **Múltiplos Servidores**: Configurar múltiplos servidores web
- **Banco de Dados**: Configurar replicação para leitura

### 11.2 Vertical
- **Aumento de Recursos**: Aumentar CPU, RAM, armazenamento
- **Otimização de Consultas**: Índices, consultas otimizadas
- **Cache**: Redis para cache de sessões e consultas frequentes

## 12. Documentação Adicional

- **Documentação da API**: Disponível em `/api/admin/` (Django Admin)
- **Documentação do Código**: Comentários e docstrings seguindo PEP 257
- **Wiki do Projeto**: Documentação detalhada de arquitetura e fluxos