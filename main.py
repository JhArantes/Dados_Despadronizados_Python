
import pandas as pd
import re
from unidecode import unidecode
from rapidfuzz import process, fuzz

# =========================
# Função de normalização
# =========================
def normalizar_texto(texto):
    if pd.isna(texto):
        return ""
    texto = texto.lower()
    texto = unidecode(texto)
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto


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

# =========================
# Normalizar colunas
# =========================
df["Bairros"] = df["Bairros"].apply(normalizar_texto)
df["Bairro_Corrigido"] = df["Bairro_Corrigido"].apply(normalizar_texto)

# Lista de bairros corretos
bairros_corretos = df["Bairro_Corrigido"].dropna().unique()
bairros_corretos_norm = [normalizar_texto(b) for b in bairros_corretos]

# =========================
# Função para encontrar melhor match
# =========================
def encontrar_bairro_correto(bairro):
    match, score, idx = process.extractOne(
        bairro,
        bairros_corretos_norm,
        scorer=fuzz.token_sort_ratio
    )

    # Threshold de segurança
    if score >= 85:
        return bairros_corretos[idx]
    else:
        return "REVISAR"


# =========================
# Aplicar padronização
# =========================
df["bairro_padronizado"] = df["Bairros"].apply(encontrar_bairro_correto)

# =========================
# Manter apenas o nome correto
# =========================
resultado = (
    df[["bairro_padronizado", "Nº de domicilios"]]
    .groupby("bairro_padronizado", as_index=False)
    .sum()
)


# =========================
# Salvar resultado
# =========================
resultado.to_excel("bairros_padronizados.xlsx", index=False)

print("✅ Padronização concluída com sucesso!")
