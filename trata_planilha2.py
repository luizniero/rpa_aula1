import pandas as pd
import re

def process_confused_excel_v5(file_path):
    """
    Processa uma planilha desorganizada, percorrendo as colunas existentes até a décima,
    para extrair nome, telefone e email. Resolução do erro 'usecols out-of-bounds'.

    Args:
        file_path (str): O caminho para o arquivo da planilha (e.g., 'confusao.xlsx').

    Returns:
        list: Uma lista de dicionários, onde cada dicionário representa um aluno
              com as chaves 'Nome', 'Telefone' e 'Email'.
    """

    # Lendo a planilha SEM especificar 'usecols' para evitar o erro de colunas fora do limite.
    # O Pandas irá inferir o número de colunas.
    df = pd.read_excel(file_path, header=None)
    
    processed_students = []
    current_student_data = {'Nome': None, 'Telefone': None, 'Email': None}
    
    # Regex para identificar padrões
    # Mais robusta para telefones: busca por 7 a 11 dígitos, opcionalmente com DDD e separadores.
    # Ex: 179999999, (17) 9999-9999, 17 99999-9999, 17-9999-9999
    phone_regex = r'\b(?:\(?\d{2,3}\)?[\s-]?\d{4,5}[-\s]?\d{4})\b|\b\d{7,11}\b'
    email_regex = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    # Aumentando o limite para garantir que pegue todos os registros, ou até 1000
    # min(1000, len(df)) garante que não vamos além do final do DataFrame
    for index in range(min(1000, len(df))):
        row = df.iloc[index]
        
        # Agrupar textos das colunas que existem, até a décima (índice 9).
        # row.iloc[:min(10, len(row))] garante que só acessamos as colunas que existem.
        combined_text_parts = [str(x).strip() for x in row.iloc[:min(10, len(row))] if pd.notna(x)]
        combined_text = ' '.join(filter(None, combined_text_parts)) # Remove strings vazias resultantes do strip
        
        # print(f"DEBUG: Linha {index}, Combined Text: '{combined_text}'")
        # print(f"DEBUG: Current student data antes: {current_student_data}")

        # --- Lógica de Detecção e Extração ---

        # 1. Tentar extrair Email primeiro (padrão mais único)
        email_match = re.search(email_regex, combined_text)
        if email_match and current_student_data['Email'] is None:
            current_student_data['Email'] = email_match.group(0)
            combined_text = combined_text.replace(email_match.group(0), '').strip()
            # print(f"DEBUG: Email detectado: {current_student_data['Email']}. Remanescente: '{combined_text}'")

        # 2. Tentar extrair Telefone (padrão único, mas pode ser confundido com números em nomes)
        phone_match = re.search(phone_regex, combined_text)
        if phone_match and current_student_data['Telefone'] is None:
            # Normaliza o número, removendo espaços e hífens para padronizar
            current_student_data['Telefone'] = re.sub(r'[\s-]', '', phone_match.group(0))
            combined_text = combined_text.replace(phone_match.group(0), '').strip()
            # print(f"DEBUG: Telefone detectado: {current_student_data['Telefone']}. Remanescente: '{combined_text}'")

        # 3. Tentar encontrar Nome
        # O nome é o que sobra, mas precisamos de uma heurística para distinguir um novo nome
        # de outras informações aleatórias na linha.
        
        # O nome geralmente não tem prefixo "telefone" ou "email"
        # E também não deve ser apenas números
        cleaned_remaining_text = re.sub(r'\b(?:telefone|email|id)\b', '', combined_text, flags=re.IGNORECASE).strip()
        cleaned_remaining_text = re.sub(r'[^a-zA-Z\s]', '', cleaned_remaining_text).strip() # Remove números e caracteres especiais do potencial nome

        # Heurística para um "novo nome":
        # - O texto remanescente não está vazio
        # - E a current_student_data ainda não tem um nome OU o texto remanescente é claramente diferente do nome atual
        # Se a linha parece ser "principal" (com um nome) e já temos dados para um aluno anterior,
        # vamos fechar o aluno anterior.
        
        if cleaned_remaining_text: # Se sobrou algo após a limpeza e remoção de padrões
            # Se já temos um aluno em processamento e ele já tem um nome
            if current_student_data['Nome'] is not None:
                # E se o aluno em processamento já tem pelo menos um telefone ou email (indicando que é um registro válido)
                if current_student_data['Telefone'] is not None or current_student_data['Email'] is not None:
                    processed_students.append(current_student_data.copy())
                # Reiniciar para o novo aluno
                current_student_data = {'Nome': None, 'Telefone': None, 'Email': None}
            
            # Atribuir o nome encontrado (se não estiver vazio e o nome ainda não tiver sido capturado para o aluno atual)
            if cleaned_remaining_text and current_student_data['Nome'] is None:
                current_student_data['Nome'] = cleaned_remaining_text
                # print(f"DEBUG: Nome atribuído: {current_student_data['Nome']}. Current: {current_student_data}")

        # print(f"DEBUG: Current student data depois: {current_student_data}\n")

    # Após o loop, adicione o último aluno processado, se houver dados remanescentes
    # Apenas se houver um nome e pelo menos um telefone ou email
    if current_student_data['Nome'] is not None and \
       (current_student_data['Telefone'] is not None or current_student_data['Email'] is not None):
        processed_students.append(current_student_data.copy())

    return processed_students

# --- Exemplo de uso: ---
file_path = 'confusao.xlsx' # Certifique-se de que este caminho está correto
students_data = process_confused_excel_v5(file_path)

# Imprime os dados de cada aluno processado
for student in students_data:
    print(student)