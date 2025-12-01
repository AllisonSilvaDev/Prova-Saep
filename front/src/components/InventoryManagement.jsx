import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/useAuth';
import axios from 'axios';
import toast, { Toaster } from 'react-hot-toast';

const API_URL = 'http://localhost:8000/api';

const InventoryManagement = () => {
  const { user } = useAuth(); // Pegando o token e user do contexto
  const [products, setProducts] = useState([]);
  const [selectedProduct, setSelectedProduct] = useState('');
  const [movementType, setMovementType] = useState('entrada');
  const [movementDate, setMovementDate] = useState(new Date().toISOString().split('T')[0]);
  const [quantity, setQuantity] = useState('');
  const [responsible, setResponsible] = useState(user?.username || '');
  const [notes, setNotes] = useState('');
  const [showMovementForm, setShowMovementForm] = useState(false);
  const [movements, setMovements] = useState([]);
  const [showMovements, setShowMovements] = useState(false);

  const token = localStorage.getItem("token")
  // Função para pegar os produtos da API
  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const response = await axios.get(`${API_URL}/products/`, {
          headers: {
            'Authorization': `Bearer ${token}`,
          },
        });

        // Verifique se a resposta é um objeto com a chave 'results' que contém um array
        if (Array.isArray(response.data)) {
          setProducts(response.data); // Se já for um array
        } else if (response.data?.results) {
          setProducts(response.data.results); // Se a resposta tiver a chave 'results'
        } else {
          setProducts([]); // Se não for o formato esperado, defina como array vazio
          console.error('Formato inesperado de resposta para produtos:', response.data);
        }
      } catch (error) {
        console.error('Erro ao buscar produtos:', error);
        toast.error('Erro ao carregar produtos');
      }
    };


    const fetchMovements = async () => {
      try {
        const response = await axios.get(`${API_URL}/movements/`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });

        // Verifica se a resposta é um array ou tem o campo 'results' com o array
        if (Array.isArray(response.data)) {
          setMovements(response.data);  // Atualiza diretamente
        } else if (Array.isArray(response.data.results)) {
          setMovements(response.data.results);  // Acesse 'results' se for o formato da resposta
        } else {
          setMovements([]);  // Caso não seja o formato esperado, define como array vazio
          console.error('Formato inesperado de resposta para movimentações:', response.data);
        }
      } catch (error) {
        console.error('Erro ao buscar movimentações:', error);
        toast.error('Erro ao carregar movimentações');
      }
    };

    fetchProducts();
    fetchMovements();
  }, [token]); // Garantir que o token seja usado nas requisições

  // Função para registrar movimentação
  const handleMovementSubmit = async (e) => {
    e.preventDefault();

    if (!selectedProduct || !quantity || !responsible) {
      toast.error('Por favor, preencha todos os campos obrigatórios.');
      return;
    }

    const quantityNum = parseInt(quantity);

    try {
      const movementData = {
        product: selectedProduct,  // Envia product_id, que será tratado no backend
        movement_type: movementType,
        quantity: quantityNum,
        movement_date: movementDate,
        responsible: responsible,
        notes: notes,
      };

      await axios.post(`${API_URL}/movements/`, movementData, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });


      // Atualizar os produtos e movimentos da API
      const productsResponse = await axios.get(`${API_URL}/products/`, {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });
      setProducts(productsResponse.data);
      console.log(productsResponse)

      const movementsResponse = await axios.get(`${API_URL}/movements/`, {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });
      setMovements(movementsResponse.data);

      // Resetar o formulário
      setSelectedProduct('');
      setQuantity('');
      setResponsible(user?.username || '');
      setNotes('');
      setShowMovementForm(false);

      toast.success('Movimentação registrada com sucesso!');
    } catch (error) {
      console.error('Error creating movement:', error);
      if (error.response?.data) {
        const errorMessage = Object.values(error.response.data).flat().join(' ');
        toast.error(errorMessage);
      } else {
        toast.error('Erro ao registrar movimentação');
      }
    }
  };

  // Função para definir o status do estoque
  const getStockStatus = (current, minimum) => {
    if (current === 0) return { text: 'ESGOTADO', color: 'bg-red-100 text-red-800' };
    if (current < minimum) return { text: 'ABAIXO DO MÍNIMO', color: 'bg-yellow-100 text-yellow-800' };
    return { text: 'NORMAL', color: 'bg-green-100 text-green-800' };
  };

  // Função para exibir o tipo de movimentação
  const getMovementTypeText = (type) => {
    return type === 'entrada' ? 'Entrada' : 'Saída';
  };

  // Exibir carregamento enquanto os dados não são carregados

  return (
    <div className="min-h-screen bg-gray-50">
      <Toaster position="top-right" />

      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div className="flex items-center">
              <button
                onClick={() => window.history.back()}
                className="mr-4 text-gray-600 hover:text-gray-900"
              >
                <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10 19l-7-7m0 0l7-7m-7 7h18" />
                </svg>
              </button>
              <h1 className="text-3xl font-bold text-gray-900">
                Gestão de Estoque
              </h1>
            </div>
            <div className="flex items-center space-x-4">
              <span className="text-sm text-gray-600">
                Bem-vindo, {user?.username || 'Usuário'}
              </span>
              <button
                onClick={() => setShowMovements(!showMovements)}
                className="bg-gray-600 hover:bg-gray-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors"
              >
                {showMovements ? 'Ocultar Movimentações' : 'Ver Movimentações'}
              </button>
              <button
                onClick={() => setShowMovementForm(true)}
                className="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors"
              >
                + Nova Movimentação
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        {/* Movement Form */}
        {showMovementForm && (
          <div className="bg-white shadow rounded-lg p-6 mb-6">
            <h2 className="text-lg font-medium text-gray-900 mb-4">
              Registrar Movimentação
            </h2>
            <form onSubmit={handleMovementSubmit} className="space-y-4">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Produto *
                  </label>
                  <select
                    required
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    value={selectedProduct}
                    onChange={(e) => setSelectedProduct(e.target.value)}
                  >
                    <option value="">Selecione um produto</option>
                    {products.map(product => (
                      <option key={product.id} value={product.id}>
                        {product.name} (Estoque: {product.current_stock} {product.unit})
                      </option>
                    ))}
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Tipo de Movimentação *
                  </label>
                  <select
                    required
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    value={movementType}
                    onChange={(e) => setMovementType(e.target.value)}
                  >
                    <option value="entrada">Entrada</option>
                    <option value="saida">Saída</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Quantidade *
                  </label>
                  <input
                    type="number"
                    required
                    min="1"
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    value={quantity}
                    onChange={(e) => setQuantity(e.target.value)}
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Data da Movimentação *
                  </label>
                  <input
                    type="date"
                    required
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    value={movementDate}
                    onChange={(e) => setMovementDate(e.target.value)}
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Responsável *
                  </label>
                  <input
                    type="text"
                    required
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                    value={responsible}
                    onChange={(e) => setResponsible(e.target.value)}
                  />
                </div>
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Observações
                </label>
                <textarea
                  rows="3"
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
                  value={notes}
                  onChange={(e) => setNotes(e.target.value)}
                />
              </div>
              <div className="flex justify-end space-x-3">
                <button
                  type="button"
                  onClick={() => {
                    setShowMovementForm(false);
                    setSelectedProduct('');
                    setQuantity('');
                    setResponsible(user?.username || '');
                    setNotes('');
                  }}
                  className="px-4 py-2 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50"
                >
                  Cancelar
                </button>
                <button
                  type="submit"
                  onClick={()=>{window.location.href = "/inventory"}}
                  className="px-4 py-2 bg-indigo-600 text-white rounded-md text-sm font-medium hover:bg-indigo-700"
                >
                  Registrar Movimentação
                </button>
              </div>
            </form>
          </div>
        )}

        {/* Products Table */}
        <div className="bg-white shadow rounded-lg overflow-hidden mb-6">
          <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-lg font-medium text-gray-900">Produtos em Estoque</h2>
          </div>
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Nome
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Categoria
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Estoque Atual
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Estoque Mínimo
                  </th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                    Status
                  </th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {Array.isArray(products) && products.map((product) => {
                  const status = getStockStatus(product.current_stock, product.minimum_stock);
                  return (
                    <tr key={product.id}>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <div>
                          <div className="text-sm font-medium text-gray-900">{product.name}</div>
                          <div className="text-sm text-gray-500">{product.description}</div>
                        </div>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {product.category}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                        {product.current_stock} {product.unit}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {product.minimum_stock} {product.unit}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <span className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${status.color}`}>
                          {status.text}
                        </span>
                      </td>
                    </tr>
                  );
                })}

              </tbody>
            </table>
          </div>
        </div>

        {/* Movements Table */}
        {showMovements && (
          <div className="bg-white shadow rounded-lg overflow-hidden">
            <div className="px-6 py-4 border-b border-gray-200">
              <h2 className="text-lg font-medium text-gray-900">Histórico de Movimentações</h2>
            </div>
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Produto
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Tipo
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Quantidade
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Data
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Responsável
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                      Observações
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {movements.map((movement) => (
                    <tr key={movement.id}>
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                        {movement.product_name}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <span className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${movement.movement_type === 'entrada'
                          ? 'bg-green-100 text-green-800'
                          : 'bg-red-100 text-red-800'
                          }`}>
                          {getMovementTypeText(movement.movement_type)}
                        </span>
                      </td>
                      <td className={`px-6 py-4 whitespace-nowrap text-sm font-medium ${movement.movement_type === 'entrada' ? 'text-green-600' : 'text-red-600'
                        }`}>
                        {movement.quantity}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {movement.movement_date}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {movement.responsible}
                      </td>
                      <td className="px-6 py-4 text-sm text-gray-500">
                        {movement.notes}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            {movements.length === 0 && (
              <div className="text-center py-8">
                <p className="text-gray-500">Nenhuma movimentação registrada.</p>
              </div>
            )}
          </div>
        )}
      </main>
    </div>
  );
};

export default InventoryManagement;
