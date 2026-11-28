#!/usr/bin/env python3
"""Agenda de contatos simples, com menu no terminal e dados salvos em JSON."""

import json
from pathlib import Path

ARQUIVO = Path(__file__).with_name("contatos.json")


def carregar():
    if ARQUIVO.exists():
        try:
            return json.loads(ARQUIVO.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("Arquivo corrompido, começando com agenda vazia.")
    return []


def salvar(contatos):
    ARQUIVO.write_text(
        json.dumps(contatos, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def mostrar(contato, indice=None):
    prefixo = f"[{indice}] " if indice is not None else ""
    print(f"{prefixo}{contato['nome']}")
    print(f"     Telefone: {contato['telefone']}")
    print(f"     E-mail:   {contato['email'] or '-'}")


def escolher_indice(contatos, acao):
    if not contatos:
        print("A agenda está vazia.")
        return None
    listar(contatos)
    entrada = input(f"\nNúmero do contato para {acao} (Enter para cancelar): ").strip()
    if not entrada:
        return None
    if entrada.isdigit() and 1 <= int(entrada) <= len(contatos):
        return int(entrada) - 1
    print("Número inválido.")
    return None


def adicionar(contatos):
    nome = input("Nome: ").strip()
    if not nome:
        print("O nome é obrigatório.")
        return
    telefone = input("Telefone: ").strip()
    if not telefone:
        print("O telefone é obrigatório.")
        return
    email = input("E-mail (opcional): ").strip()
    contatos.append({"nome": nome, "telefone": telefone, "email": email})
    contatos.sort(key=lambda c: c["nome"].lower())
    salvar(contatos)
    print("Contato adicionado!")


def listar(contatos):
    if not contatos:
        print("A agenda está vazia.")
        return
    print(f"\n--- {len(contatos)} contato(s) ---")
    for i, c in enumerate(contatos, start=1):
        mostrar(c, i)


def buscar(contatos):
    termo = input("Buscar por nome, telefone ou e-mail: ").strip().lower()
    if not termo:
        return
    achados = [
        c for c in contatos
        if termo in c["nome"].lower()
        or termo in c["telefone"].lower()
        or termo in c["email"].lower()
    ]
    if not achados:
        print("Nenhum contato encontrado.")
        return
    print(f"\n--- {len(achados)} resultado(s) ---")
    for c in achados:
        mostrar(c)


def editar(contatos):
    i = escolher_indice(contatos, "editar")
    if i is None:
        return
    c = contatos[i]
    print("Deixe em branco para manter o valor atual.")
    c["nome"] = input(f"Nome [{c['nome']}]: ").strip() or c["nome"]
    c["telefone"] = input(f"Telefone [{c['telefone']}]: ").strip() or c["telefone"]
    c["email"] = input(f"E-mail [{c['email']}]: ").strip() or c["email"]
    contatos.sort(key=lambda x: x["nome"].lower())
    salvar(contatos)
    print("Contato atualizado!")


def remover(contatos):
    i = escolher_indice(contatos, "remover")
    if i is None:
        return
    confirma = input(f"Remover '{contatos[i]['nome']}'? (s/N): ").strip().lower()
    if confirma == "s":
        contatos.pop(i)
        salvar(contatos)
        print("Contato removido.")
    else:
        print("Operação cancelada.")


def main():
    contatos = carregar()
    opcoes = {
        "1": ("Adicionar contato", adicionar),
        "2": ("Listar contatos", listar),
        "3": ("Buscar contato", buscar),
        "4": ("Editar contato", editar),
        "5": ("Remover contato", remover),
    }
    while True:
        print("\n===== AGENDA DE CONTATOS =====")
        for chave, (texto, _) in opcoes.items():
            print(f"{chave}. {texto}")
        print("0. Sair")
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("Até logo!")
            break
        if escolha in opcoes:
            opcoes[escolha][1](contatos)
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
