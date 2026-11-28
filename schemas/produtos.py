from pydantic import BaseModel

class EntradaCriarProduto(BaseModel):
    nome: str
    preco: float
    estoque: int
class SaidaCriarProduto(BaseModel):
    mensagem: str
    id: int
    nome: str
    preco: float
    estoque: int
    ativo: bool

class SaidaListarProdutos(BaseModel):
    id: int
    nome: str
    preco: float
    estoque: int
    ativo: bool

class AtualizarProduto(BaseModel):
    id: int
    nome: str
    preco: float
    estoque: int
    ativo: bool
class SaidaAtualizarProduto(BaseModel):
    mensagem: str
    id: int
    nome: str
    preco: float
    estoque: int
    ativo: bool

class EntradaAtualizarAtivo(BaseModel):
    ativo: bool
class SaidaAtualizarAtivo(BaseModel):
    mensagem: str
    ativo: bool

class SaidaDeletarProduto(BaseModel):
    mensagem: str
    id: int
    nome: str
