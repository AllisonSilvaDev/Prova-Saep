-- Database: saep_db

-- Drop tables if they exist (for clean setup)
DROP TABLE IF EXISTS inventory_movements;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS users;

-- Create users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create products table
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    category VARCHAR(50) NOT NULL,
    material VARCHAR(50),
    size VARCHAR(20),
    weight DECIMAL(10,2),
    unit VARCHAR(20) NOT NULL,
    minimum_stock INTEGER DEFAULT 0,
    current_stock INTEGER DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Create inventory_movements table
CREATE TABLE inventory_movements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    movement_type VARCHAR(10) NOT NULL CHECK (movement_type IN ('entrada', 'saida')),
    quantity INTEGER NOT NULL,
    movement_date DATETIME NOT NULL,
    responsible VARCHAR(100) NOT NULL,
    notes TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE CASCADE
);

-- Insert sample data for users
INSERT INTO users (username, password_hash, full_name) VALUES 
('admin', '$2a$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Administrador do Sistema'),
('almoxarifado', '$2a$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'Usuário Almoxarifado');

-- Insert sample data for products
INSERT INTO products (name, description, category, material, size, weight, unit, minimum_stock, current_stock) VALUES 
('Martelo de Borracha', 'Martelo com cabeça de borracha e cabo de madeira', 'Martelos', 'Borracha/Madeira', '300g', 0.3, 'unidade', 5, 15),
('Martelo de Aço', 'Martelo com cabeça e cabo de aço', 'Martelos', 'Aço', '500g', 0.5, 'unidade', 3, 8),
('Chave de Fenda Isolante', 'Chave de fenda com revestimento isolante', 'Chaves de Fenda', 'Aço/Plástico', '150mm', 0.1, 'unidade', 10, 25),
('Chave de Fenda Ponta Magnética', 'Chave de fenda com ponta magnética', 'Chaves de Fenda', 'Aço', '100mm', 0.08, 'unidade', 8, 12),
('Alicate Universal', 'Alicate multiuso com diversas funções', 'Alicates', 'Aço', '200mm', 0.2, 'unidade', 6, 18),
('Serra Manual', 'Serra para madeira com lâmina afiada', 'Serras', 'Aço/Madeira', '300mm', 0.4, 'unidade', 2, 5);

-- Insert sample data for inventory movements
INSERT INTO inventory_movements (product_id, movement_type, quantity, movement_date, responsible, notes) VALUES 
(1, 'entrada', 20, '2024-12-01 09:00:00', 'Fornecedor ABC', 'Compra mensal'),
(1, 'saida', 5, '2024-12-02 14:30:00', 'João Silva', 'Uso na linha de produção'),
(2, 'entrada', 10, '2024-12-01 10:00:00', 'Fornecedor XYZ', 'Compra de emergência'),
(2, 'saida', 2, '2024-12-03 11:15:00', 'Maria Santos', 'Manutenção preventiva'),
(3, 'entrada', 30, '2024-12-01 08:30:00', 'Fornecedor ABC', 'Estoque padrão'),
(3, 'saida', 5, '2024-12-02 16:45:00', 'Pedro Oliveira', 'Entrega para cliente');

-- Create indexes for better performance
CREATE INDEX idx_products_name ON products(name);
CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_movements_product_id ON inventory_movements(product_id);
CREATE INDEX idx_movements_date ON inventory_movements(movement_date);