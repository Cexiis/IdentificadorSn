📦 SN Check

Aplicação desktop desenvolvida em Python para leitura e validação de serial numbers, com identificação automática de modelo e registro de logs em arquivos Excel.

🚀 Funcionalidades

🔍 Leitura de serial em tempo real

🧠 Identificação automática de modelo com base no serial

📝 Registro automático de logs (Data + Serial)

📁 Geração de arquivos Excel organizados por data

🎨 Interface moderna utilizando ttkbootstrap

⌨️ Suporte a leitura via Enter (ideal para leitores de código de barras)

🖥️ Interface

Interface simples, intuitiva e otimizada para uso operacional:

Campo para inserção de serial

Exibição do modelo identificado

Feedback visual por cores (status)

🛠️ Tecnologias Utilizadas

Python 3.x

Tkinter

ttkbootstrap

OpenPyXL

📂 Estrutura de Logs

Os logs são gerados automaticamente em pastas organizadas por data:

📁 18.03.2026/
   └── 18.03.2026.xlsx

Cada arquivo contém:

Data	Serial
18/03/2026 12:00	0000XXXXXXX
⚙️ Como Executar
1. Clone o repositório
git clone https://github.com/seu-usuario/seu-repo.git
2. Acesse a pasta
cd seu-repo
3. Instale as dependências
pip install openpyxl ttkbootstrap
4. Execute o programa
python seu_arquivo.py
🧩 Lógica de Identificação

O sistema identifica o modelo com base em padrões contidos no serial:

Padrão	Modelo
0000YML	1
0000Y73	2
0000KMQ	3
0000KMJ	4
000019G	5
00001AN	6
0000HUT	7
0000Q1F	8

Caso não identificado:

⚠️ Exibe: Modelo não identificado

💡 Melhorias Futuras

Integração com banco de dados

Exportação para CSV

Dashboard com métricas

Leitura automática via scanner (modo contínuo)

API para integração com outros sistemas

👨‍💻 Autor

Desenvolvido por Caio César
Profissional de TI com +13 anos de experiência, atuando como IT Support Analyst SR, com foco em automação e desenvolvimento em Python.

📄 Licença

Este projeto é de uso interno / corporativo.
Sinta-se à vontade para adaptar conforme sua necessidade.
