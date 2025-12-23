import pandas as pd

# =========================
# Carregar planilha
# =========================
caminho_planilha = "C:\\Users\\joaoh\\Downloads\\jaboatão_tratado (1).xlsx"

df = pd.read_excel(
    caminho_planilha,
    sheet_name="Base",
    usecols="A:C",
    header=0     # Pula o cabeçalho se existir
)


print(df.head())