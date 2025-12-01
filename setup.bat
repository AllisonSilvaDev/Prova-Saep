@echo off
echo ========================================
echo  Setup do Sistema de Gestão de Estoque
echo ========================================
echo.

echo [1/4] Instalando dependências do backend...
cd back
python -m venv venv >nul 2>&1
call venv\Scripts\activate >nul 2>&1
pip install -r requirements.txt
echo    ✅ Dependências do backend instaladas

echo.
echo [2/4] Populando banco de dados...
python populate_db.py
echo    ✅ Banco de dados populado

echo.
echo [3/4] Iniciando servidor Django...
start "Django Server" cmd /k "python manage.py runserver"
echo    ✅ Servidor Django iniciado em http://localhost:8000

echo.
echo [4/4] Instalando dependências do frontend...
cd ..\front
call npm install
echo    ✅ Dependências do frontend instaladas

echo.
echo ========================================
echo  Setup concluído!
echo ========================================
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Dados de acesso:
echo - Admin: admin / admin123
echo - Almoxarifado: almoxarifado / almoxarifado123
echo.
echo Pressione qualquer tecla para abrir o frontend...
pause >nul
start http://localhost:3000