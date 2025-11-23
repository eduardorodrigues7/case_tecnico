import sqlite3
from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional, List

DB_FILE = "petdb.sqlite"

@dataclass
class Pet:
    id: Optional[int]
    nome: str
    especie: str
    idade: Optional[int]
    data_entrada: str   # formato YYYY-MM-DD
    descricao: Optional[str]

def get_conn():
    return sqlite3.connect(DB_FILE)

def init_db():
    with get_conn() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS pet (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            especie TEXT NOT NULL,
            idade INTEGER,
            data_entrada TEXT NOT NULL,
            descricao TEXT
        );
        """)
        conn.commit()

def insert_pet(p: Pet) -> int:
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO pet (nome, especie, idade, data_entrada, descricao) VALUES (?, ?, ?, ?, ?)",
            (p.nome, p.especie, p.idade, p.data_entrada, p.descricao)
        )
        conn.commit()
        return cur.lastrowid

def list_pets() -> List[Pet]:
    with get_conn() as conn:
        cur = conn.execute("SELECT id, nome, especie, idade, data_entrada, descricao FROM pet ORDER BY id")
        rows = cur.fetchall()
        return [Pet(*row) for row in rows]

def find_pet(pet_id: int) -> Optional[Pet]:
    with get_conn() as conn:
        cur = conn.execute("SELECT id, nome, especie, idade, data_entrada, descricao FROM pet WHERE id = ?", (pet_id,))
        row = cur.fetchone()
        return Pet(*row) if row else None

def update_pet(p: Pet) -> bool:
    with get_conn() as conn:
        cur = conn.execute(
            "UPDATE pet SET nome = ?, especie = ?, idade = ?, data_entrada = ?, descricao = ? WHERE id = ?",
            (p.nome, p.especie, p.idade, p.data_entrada, p.descricao, p.id)
        )
        conn.commit()
        return cur.rowcount > 0

def delete_pet(pet_id: int) -> bool:
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM pet WHERE id = ?", (pet_id,))
        conn.commit()
        return cur.rowcount > 0

def validate_date(s: str) -> bool:
    try:
        datetime.strptime(s, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def read_pet_input(existing_id: Optional[int] = None) -> Optional[Pet]:
    nome = input("Nome (obrigatório): ").strip()
    if not nome:
        print("Nome é obrigatório.")
        return None
    especie = input("Espécie (obrigatório): ").strip()
    if not especie:
        print("Espécie é obrigatória.")
        return None
    idade_str = input("Idade (opcional, inteiro): ").strip()
    idade = None
    if idade_str:
        if not idade_str.isdigit():
            print("Idade inválida.")
            return None
        idade = int(idade_str)
        if not (0 <= idade <= 100):
            print("Idade fora do intervalo aceitável (0-100).")
            return None
    data = input("Data de entrada (AAAA-MM-DD) (obrigatório): ").strip()
    if not validate_date(data):
        print("Data inválida. Use formato AAAA-MM-DD.")
        return None
    descricao = input("Descrição (opcional): ").strip() or None
    return Pet(existing_id, nome, especie, idade, data, descricao)

def menu():
    print("\n--- PET CRUD (Python) ---")
    print("1 - Listar pets")
    print("2 - Buscar por ID")
    print("3 - Cadastrar pet")
    print("4 - Atualizar pet")
    print("5 - Deletar pet")
    print("0 - Sair")

def main():
    init_db()
    while True:
        menu()
        opt = input("Escolha: ").strip()
        if opt == "1":
            pets = list_pets()
            if not pets:
                print("Nenhum pet cadastrado.")
            else:
                for p in pets:
                    print(p)
        elif opt == "2":
            try:
                pid = int(input("ID: ").strip())
                pet = find_pet(pid)
                print(pet if pet else "Pet não encontrado.")
            except ValueError:
                print("ID inválido.")
        elif opt == "3":
            p = read_pet_input(None)
            if p:
                new_id = insert_pet(p)
                print(f"Pet cadastrado com ID {new_id}")
        elif opt == "4":
            try:
                pid = int(input("ID do pet a atualizar: ").strip())
                existing = find_pet(pid)
                if not existing:
                    print("Pet não encontrado.")
                    continue
                print("Preencha os dados (reinsira todos os campos):")
                p = read_pet_input(pid)
                if p:
                    ok = update_pet(p)
                    print("Atualizado." if ok else "Falha ao atualizar.")
            except ValueError:
                print("ID inválido.")
        elif opt == "5":
            try:
                pid = int(input("ID do pet a deletar: ").strip())
                ok = delete_pet(pid)
                print("Deletado." if ok else "Não encontrado/erro.")
            except ValueError:
                print("ID inválido.")
        elif opt == "0":
            print("Tchau")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()