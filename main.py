from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlmodel import SQLModel, Field, create_engine, Session, select, Relationship
from sqlalchemy import event
from sqlalchemy.exc import IntegrityError

sqlite_url = "sqlite:///personagens.db"
engine = create_engine(sqlite_url)

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

app = FastAPI()

class Personagem(SQLModel, table=True):
    casa: "Casa" = Relationship(back_populates="personagens")
    id: int | None = Field(default=None, primary_key=True)
    nome: str
    titulo: str | None = None
    idade: int | None = Field(default=None, ge=0)
    vivo: bool = True
    casa_id: int | None = Field(default=None, foreign_key="casa.id")

class Casa(SQLModel, table=True):
    personagens: list["Personagem"] = Relationship(back_populates="casa")
    id: int | None = Field(default=None, primary_key=True)
    nome: str
    lema: str
    regiao: str

SQLModel.metadata.create_all(engine)
def get_session():
    with Session(engine) as session:
        yield session

class PersonagemCreate(BaseModel):
    nome: str
    casa_id: int | None = None
    titulo: str | None = None
    idade: int | None = Field(default=None, ge=0)
    vivo: bool = True

class CasaCreate(BaseModel):
    nome: str
    lema: str
    regiao: str

class PersonagemResumoResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: int
    nome: str
    titulo: str | None = None
    idade: int | None = None
    vivo: bool

class CasaResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: int
    nome: str
    lema: str
    regiao: str
    personagens: list[PersonagemResumoResponse] = []

class PersonagemResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: int
    nome: str
    casa_id: int | None = None
    titulo: str | None = None
    idade: int | None = None
    vivo: bool
    casa: CasaResponse | None = None

@app.post("/casas", status_code=201)
def cadastrar_casa(dados:CasaCreate, session: Session = Depends(get_session)):
    nova_casa = Casa(nome=dados.nome, lema=dados.lema, regiao=dados.regiao)
    session.add(nova_casa)
    session.commit()
    session.refresh(nova_casa)
    return nova_casa

@app.post("/personagens", status_code=201, response_model=PersonagemResponse)
def cadastrar_personagem(dados: PersonagemCreate, session: Session = Depends(get_session)):
    novo_personagem = Personagem(nome=dados.nome, casa_id=dados.casa_id, titulo=dados.titulo, idade=dados.idade, vivo=dados.vivo)
    try:
        session.add(novo_personagem)
        session.commit()
        session.refresh(novo_personagem)
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Casa nao encontrada")
    return novo_personagem

@app.get("/casas")
def listar_casas(session: Session = Depends(get_session)):
    casas_db = session.exec(select(Casa)).all()
    return casas_db

@app.get("/personagens", response_model=list[PersonagemResponse])
def listar_personagens(session: Session = Depends(get_session), limit: int= 10, offset: int = 0):
    personagens_db = session.exec(select(Personagem).offset(offset).limit(limit)).all()
    return personagens_db

@app.get("/personagens/{id}", response_model=PersonagemResponse)
def listar_personagem_id(id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, id)
    if personagem is None:
        raise HTTPException(status_code=404, detail="Personagem nao encontrado")
    return personagem

@app.get("/casas/{id}", response_model=CasaResponse)
def listar_casa_id(id:int, session: Session = Depends(get_session)):
    casa = session.get(Casa, id)
    if casa is None:
        raise HTTPException(status_code=404, detail="Casa nao encontrada")
    return casa
    

@app.put("/personagens/{id}", response_model=PersonagemResponse)
def atualizar_personagem(id: int, dados: PersonagemCreate, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, id)
    if personagem is None:
        raise HTTPException(status_code=404, detail="Personagem nao encontrado")
    dados_dict = dados.model_dump()
    personagem.sqlmodel_update(dados_dict)
    session.add(personagem)
    session.commit()
    session.refresh(personagem)
    return personagem
    

@app.delete("/personagens/{id}")
def deletar_personagem(id: int, session: Session = Depends(get_session)):
    personagem = session.get(Personagem, id)
    if personagem is None:
        raise HTTPException(status_code=404, detail="Personagem nao encontrado")
    session.delete(personagem)
    session.commit()
    return {"mensagem": "Sucesso!"}