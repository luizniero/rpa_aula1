import pandas as pd
import re

def process_structured_confused_excel_v3(file_path):
    """
    Processa uma planilha desorganizada, com estrutura de bloco por aluno,
    para extrair nome, telefone e email.

    Args:
        file_path (str): O caminho para o arquivo da planilha (e.g., 'confusao.xlsx').

    Returns:
        list: Uma lista de dicionários, onde cada dicionário representa um aluno
              com as chaves 'Nome', 'Telefone' e 'Email'.
    """

    # Lendo a planilha, sem cabeçalho e especificando as colunas que podem ter dados
    # Mantenho as primeiras 4 colunas, pois parece que os dados relevantes estão até a coluna 3 (índice 3)
    df = pd.read_excel(file_path, header=None, usecols=range(4))
    
    processed_students = []
    current_student_data = {'Nome': None, 'Telefone': None, 'Email': None}
    
    # Regex para identificar padrões (agora aplicadas aos valores diretos)
    # Ajustando regex para ser mais flexível com números de telefone
    # Ex: 179999999, 17 888888, 17 7744411
    # Assumo que são 9, 7 ou 8 dígitos, opcionalmente com DDD na frente.
    phone_number_regex = r'(\d{2,3}[\s-]?\d{7,9})'
    email_regex = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

    # Itera até a linha 1000 ou o final do DataFrame, o que for menor
    for index in range(min(1000, len(df))):
        row = df.iloc[index]
        
        # Obter os valores das colunas 1 e 2 (índices 1 e 2)
        # Usamos .astype(str) para garantir que tudo seja string antes de strip/lower
        col1_value = str(row[1]).strip().lower() if pd.notna(row[1]) else ''
        col2_value = str(row[2]).strip() if pd.notna(row[2]) else ''
        
        # print(f"DEBUG: Linha {index}, Coluna 1: '{col1_value}', Coluna 2: '{col2_value}'")
        # print(f"DEBUG: Current student data antes: {current_student_data}")

        # 1. Detecção de um Novo Aluno (Nome)
        # Se a Coluna 1 está vazia E a Coluna 2 tem um valor que NÃO é um telefone ou email (provavelmente um nome)
        if not col1_value and col2_value and \
           not re.search(email_regex, col2_value) and \
           not re.search(phone_number_regex, col2_value):
            
            # Se já temos um aluno em processamento (com nome)
            if current_student_data['Nome'] is not None:
                # E se esse aluno tem pelo menos um Telefone ou Email preenchido, salvamos ele.
                if current_student_data['Telefone'] is not None or current_student_data['Email'] is not None:
                    processed_students.append(current_student_data.copy())
                # De qualquer forma, resetamos para o novo aluno
                current_student_data = {'Nome': None, 'Telefone': None, 'Email': None}
            
            # Atribuir o nome encontrado à nova entrada de aluno
            current_student_data['Nome'] = col2_value
            # print(f"DEBUG: Nome detectado: {col2_value}. current_student_data: {current_student_data}")

        # 2. Tentar encontrar telefone
        # Se 'telefone' está na Coluna 1 e ainda não temos telefone para o aluno atual
        if 'telefone' in col1_value and current_student_data['Telefone'] is None:
            phone_match = re.search(phone_number_regex, col2_value)
            if phone_match:
                # Normaliza o número, removendo espaços e hífens
                current_student_data['Telefone'] = re.sub(r'[\s-]', '', phone_match.group(0))
                # print(f"DEBUG: Telefone detectado: {current_student_data['Telefone']}. current_student_data: {current_student_data}")
        
        # 3. Tentar encontrar email
        # Se 'email' está na Coluna 1 e ainda não temos email para o aluno atual
        if 'email' in col1_value and current_student_data['Email'] is None:
            email_match = re.search(email_regex, col2_value)
            if email_match:
                current_student_data['Email'] = email_match.group(0)
                # print(f"DEBUG: Email detectado: {current_student_data['Email']}. current_student_data: {current_student_data}")
        
        # print(f"DEBUG: Current student data depois: {current_student_data}\n")

    # Após o loop, adicione o último aluno processado, se houver dados remanescentes
    # Apenas se houver um nome e pelo menos um telefone ou email
    if current_student_data['Nome'] is not None and \
       (current_student_data['Telefone'] is not None or current_student_data['Email'] is not None):
        processed_students.append(current_student_data.copy())

    return processed_students

# --- Exemplo de uso: ---
file_path = 'confusao.xlsx' # Certifique-se de que este caminho está correto
students_data = process_structured_confused_excel_v3(file_path)

# Imprime os dados de cada aluno processado
for student in students_data:
    print(student)