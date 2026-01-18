from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

title = "API de gerenciamento de tarefas"
description = "Sistema para gerenciar tarefas pessoais"
version = "1.0.0" 

class CriarTarefa(BaseModel):
    nome: str
    descricao: str
    class Config:
        json_schema_extra = {
            "example": {
                "nome": "estudar fastapi",
                "descricao": "completar a tarefa"
            }
        }




class Tarefa(BaseModel):
    id: int
    nome: str
    descricao: str
    concluida: bool = False

tarefas_db: List[Tarefa] = []
contador_id: int = 0

###DECORADORES###
@app.post("/tarefas", response_model=Tarefa, status_code=status.HTTP_201_CREATED, summary="Criar nova tarefa", tags=["Tarefas"])
def criar_tarefa(tarefa: CriarTarefa):
    """Cria uma nova tarefa com nome e descricao"""
    global contador_id
    contador_id += 1
    nova_tarefa = Tarefa(
        id=contador_id,
        nome=tarefa.nome,
        descricao=tarefa.descricao,
        concluida=False
    )
    tarefas_db.append(nova_tarefa)
    return nova_tarefa

@app.get("/tarefas", response_model=List[Tarefa], summary="Listar todas as tarefas", status_code=status.HTTP_200_OK, description="Retorna todas as tarefas cadastradas", tags=["Tarefas"])
def listar_tarefas():
    """retornar todas as tarefas decoradas"""
    return tarefas_db

@app.put("/tarefas/{tarefa_id}/concluir", response_model=Tarefa, summary="Marcar tarefa como concluida", tags=["Tarefas"])
def concluir_tarefa(tarefa_id: int):
    """Marcar tarefa como concluida"""
    for tarefa in tarefas_db:
        if tarefa.id == tarefa_id:
            tarefa.concluida = True
            return  tarefa
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")

@app.delete("/tarefas/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT, summary="remover uma tarefa", tags=["Tarefas"])
def deletar_tarefa(tarefa_id: int):
    """Remover permanentemente uma tarefa do sistema"""
    for tarefa in tarefas_db:
        if tarefa.id == tarefa_id:
            tarefas_db.remove(tarefa)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")
