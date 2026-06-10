import json

# Configurações
JSON_MIN_FILE = 'data_min.json'
HTML_OUTPUT = 'dashboard_min.html'

# Mapeamento para o Dashboard voltar a mostrar nomes bonitos
NOMES_MAP = {
    "prd": "devoteam-aws-prd",
    "e2e": "devoteam-aws-e2e",
    "tst": "devoteam-aws-tst",
    "backups": "devoteam-aws-backups"
}

def gerar_html():
    try:
        # Carrega o mapa para injetar no JS
        js_map = json.dumps(NOMES_MAP)

        html_content = f"""
<!DOCTYPE html>
<html lang="pt-pt">
<head>
    <meta charset="UTF-8">
    <title>AWS Dashboard - Minimized Data</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        :root {{ --primary: #2563eb; --bg: #f8fafc; }}
        body {{ font-family: 'Segoe UI', sans-serif; background: var(--bg); padding: 20px; }}
        .container {{ max-width: 1100px; margin: auto; }}
        .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
        .card {{ background: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 20px; }}
        h1 {{ color: var(--primary); }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Dashboard AWS (Dados Otimizados)</h1>
        
        <div class="card">
            <h2>Evolução Diária ($)</h2>
            <canvas id="lineChart"></canvas>
        </div>

        <div class="grid">
            <div class="card">
                <h2>Custo por Conta</h2>
                <canvas id="pieChart"></canvas>
            </div>
            <div class="card">
                <h2>Custo por Tipo de Serviço</h2>
                <canvas id="barChart"></canvas>
            </div>
        </div>
    </div>

    <script>
        const NOMES = {js_map};

        async function init() {{
            try {{
                const res = await fetch('{JSON_MIN_FILE}');
                const raw = await res.json();
                
                // O primeiro elemento ["a", "t", "d", "c"] é o cabeçalho, vamos ignorá-lo
                const data = raw.slice(1);

                const resumoContas = {{}};
                const resumoDatas = {{}};
                const resumoTipos = {{}};

                data.forEach(item => {{
                    // Desestruturação por posição: a=0, t=1, d=2, c=3
                    const [acc, tipo, dataYYMMDD, custo] = item;
                    
                    const nomeConta = NOMES[acc] || acc;
                    const dataFormatada = "20" + dataYYMMDD.substring(0,2) + "-" + dataYYMMDD.substring(2,4) + "-" + dataYYMMDD.substring(4,6);

                    resumoContas[nomeConta] = (resumoContas[nomeConta] || 0) + custo;
                    resumoDatas[dataFormatada] = (resumoDatas[dataFormatada] || 0) + custo;
                    resumoTipos[tipo] = (resumoTipos[tipo] || 0) + custo;
                }});

                render(resumoContas, resumoDatas, resumoTipos);
            }} catch (e) {{
                console.error("Erro ao carregar dados:", e);
            }}
        }}

        function render(contas, datas, tipos) {{
            const cores = ['#2563eb', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'];
            
            // Gráfico de Linha
            new Chart(document.getElementById('lineChart'), {{
                type: 'line',
                data: {{
                    labels: Object.keys(datas).sort(),
                    datasets: [{{ 
                        label: 'Custo Diário', 
                        data: Object.keys(datas).sort().map(k => datas[k]),
                        borderColor: '#2563eb',
                        tension: 0.3,
                        fill: true,
                        backgroundColor: 'rgba(37, 99, 235, 0.1)'
                    }}]
                }}
            }});

            // Gráfico de Pizza (Contas)
            new Chart(document.getElementById('pieChart'), {{
                type: 'doughnut',
                data: {{
                    labels: Object.keys(contas),
                    datasets: [{{ data: Object.values(contas), backgroundColor: cores }}]
                }}
            }});

            // Gráfico de Barras (Tipos de Uso)
            new Chart(document.getElementById('barChart'), {{
                type: 'bar',
                data: {{
                    labels: Object.keys(tipos),
                    datasets: [{{ label: 'Custo por Serviço', data: Object.values(tipos), backgroundColor: '#10b981' }}]
                }}
            }});
        }}

        init();
    </script>
</body>
</html>
        """
        with open(HTML_OUTPUT, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"Sucesso! Dashboard gerado em: {HTML_OUTPUT}")

    except Exception as e:
        print(f"Erro ao criar o dashboard: {e}")

if __name__ == "__main__":
    gerar_html()