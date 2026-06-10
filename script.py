import json
from datetime import datetime, timedelta

INPUT_FILE = 'data.json'
OUTPUT_FILE = 'data_min.json'

def minimize():
    # Data de corte: 90 dias atrás de 24-04-2026
    hoje = datetime(2026, 4, 24)
    corte = hoje - timedelta(days=90)

    try:
        with open(INPUT_FILE, 'r') as f:
            dados = json.load(f)

        # Cabeçalho ultra-curto: a(ccount), t(ype), d(ate), c(ost)
        # Usamos uma lista de listas para eliminar a repetição das chaves do JSON
        resultado = [["a", "t", "d", "c"]] 

        for item in dados:
            data_obj = datetime.strptime(item['usage_date'], '%Y-%m-%d')
            
            if data_obj >= corte:
                # Limpeza de strings: remove prefixos comuns para poupar tokens
                acc = item['account'].replace('devoteam-aws-', '')
                
                # Data em formato YYMMDD (ex: 260424) ocupa menos espaço
                data_curta = data_obj.strftime('%y%m%d')
                
                # Usage type simplificado (opcional: podes adicionar um .replace() aqui também)
                tipo = item['usage_type']
                
                custo = round(item['cost'], 2)

                resultado.append([acc, tipo, data_curta, custo])

        # GRAVAÇÃO CORRIGIDA:
        # separators remove os espaços entre vírgulas e dois-pontos no ficheiro final
        with open(OUTPUT_FILE, 'w') as f:
            json.dump(resultado, f, separators=(',', ':'))

        print(f"Sucesso! Ficheiro {OUTPUT_FILE} gerado com compressão máxima.")

    except Exception as e:
        print(f"Erro no processamento: {e}")

if __name__ == "__main__":
    minimize()
    