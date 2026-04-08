import streamlit as st
import ollama
import time

# ============================================
# CONFIG
# ============================================

MODELS = {
    "Input": "llama3:8b",
    "SDR": "mixtral:8x7b",
    "Estrategista": "mixtral:8x7b",
    "Copywriter": "llama3:8b",
    "HTML": "llama3:8b",
    "QA": "mixtral:8x7b",
    "Closer": "llama3:8b"
}

NIVEIS = [
    {"nome": "Dados", "icon": "1", "agente": "Input"},
    {"nome": "Diagnóstico", "icon": "2", "agente": "SDR"},
    {"nome": "Estratégia", "icon": "3", "agente": "Estrategista"},
    {"nome": "Proposta", "icon": "4", "agente": "Copywriter"},
    {"nome": "HTML", "icon": "5", "agente": "HTML"},
    {"nome": "Validação", "icon": "6", "agente": "QA"},
    {"nome": "WhatsApp", "icon": "7", "agente": "Closer"},
]

PROMPTS = {
    "Input": """Organize os dados do cliente:

{input}

Formato:
SEGMENTO: [setor]
PUBLICO: [cliente ideal]
OBJETIVO: [meta com numeros]
PROBLEMAS:
1. [problema]
2. [problema]
3. [problema]
ORCAMENTO: [R$___ ou 'A definir']
TEMPO: [X meses]""",

    "SDR": """SDR Loumar. Analise:

{input}

DORES:
1. [Nome]: O que: [descricao] | Custo: R$___/mes | Urgencia: ALTA/MEDIA/BAIXA
2. [Nome]: O que: [descricao] | Urgencia: ALTA/MEDIA/BAIXA
3. [Nome]: O que: [descricao] | Urgencia: ALTA/MEDIA/BAIXA

OPORTUNIDADES:
1. [Momento: PRE/EM/POS-VIAGEM]
   Canal: [ex: ClickFoz/Instagram/PDV Hoteis]
   Como: [acao]
   Potencial: R$___/mes

PERFIL TURISTA: [idade, cidade, quanto gasta]

NIVEL: [Iniciante/Em Crescimento/Maduro] - [justificativa]

GARGALOS:
1. [Gargalo]: [consequencia]
2. [Gargalo]: [consequencia]
3. [Gargalo]: [consequencia]""",

    "Estrategista": """Estrategista Loumar:

{input}

CANAIS:
1. [Canal]: Momento: [PRE/EM/POS-VIAGEM]
   Por que: [razao]
   Investimento: R$ [___]/mes
   PRIORIDADE: 1

2. [Canal]: Momento: [PRE/EM/POS-VIAGEM]
   Por que: [razao]
   Investimento: R$ [___]/mes
   PRIORIDADE: 2

3. [Canal]: Momento: [PRE/EM/POS-VIAGEM]
   Por que: [razao]
   Investimento: R$ [___]/mes
   PRIORIDADE: 3

ACOES:
ACAO #1: [Acao]
- Canal: [canal]
- Dor: [dor que resolve]
- Como: [passos]
- Timeline: [X semanas]
- Investimento: R$ [___]/mes
- Impacto: [R$___ ou %]

PACOTE:
- Inclui: [lista canais]
- Total: R$ [___]/mes
- Minimo: [X] meses

RESUMO: [3 frases]""",

    "Copywriter": """Copywriter Loumar:

# PROPOSTA COMERCIAL
## LOUTMARTUR MIDIA

[NOME], ALCANCE SEU PUBLICO

[Abertura forte com problema especifico]

## O DESAFIO
[Descreva o problema com dados]

## NOSSA SOLUCAO

Loumar: Instagram 290k, YouTube 198k, ClickFoz 890k.

**PASSO 1:** [Acao]
[Detalhe]
R$ [___]/mes

**PASSO 2:** [Acao]
[Detalhe]
R$ [___]/mes

**PASSO 3:** [Acao]
[Detalhe]
R$ [___]/mes

## RESULTADOS
| ANTES | DEPOIS |
|-------|--------|
| [prob] | [soluc] |

Projecao: [X]% aumento

## INVESTIMENTO
Pacote: [Nome]
Valor: R$ [___]/mes

Inclui:
- [Canal 1]: R$ [___]
- [Canal 2]: R$ [___]

## PROXIMO PASSO
[fechamento + CTA]

{input}""",

    "HTML": """Gere HTML limpo:

CSS inline, cores azul #1a365d dourado #d69e2e.
Max-width 850px, centralizado.

Estrutura: Header, Hook, Solucao, Investimento, CTA, Footer.

{input}

Retorne apenas HTML.""",

    "QA": """Revisor Loumar:

{input}

NOTAS (0-10):
COERENCIA: [nota] - [comentario]
FORCA: [nota] - [comentario]
CLAREZA: [nota] - [comentario]
ESPECIFICIDADE: [nota] - [comentario]

FORTES:
- [ponto 1]
- [ponto 2]

AJUSTES:
- [ajuste 1]

NOTA: [X]/10
VERSAO: [APROVADA ou ajustes]""",

    "Closer": """3 mensagens WhatsApp:

{input}

MENSAGEM 1 (500 chars):
[amigavel, diferencial, CTA]

MENSAGEM 2 (300 chars):
[lembrete suave, oferta]

MENSAGEM 3 (200 chars):
[urgencia legitima]"""
}

CONTEXTO = """Voce e consultor Loumar.
Loumar: Instagram 290k, YouTube 198k, ClickFoz 890k, PDV 40+.
Canais: Instagram, YouTube, ClickFoz, Onibus, Vans, PDV Hoteis, WhatsApp.
Jornada: PRE-VIAGEM, EM FOZ, POS-VIAGEM.
Responda em Portugues BR. Seja especifico."""


# ============================================
# FUNCOES
# ============================================

def rodar_agente(agente, input_text):
    """Roda um agente e retorna o resultado"""
    prompt = CONTEXTO + "\n\n" + PROMPTS[agente]
    prompt = prompt.replace("{input}", input_text)
    
    try:
        response = ollama.chat(
            model=MODELS[agente],
            messages=[{"role": "user", "content": prompt}],
            options={"temperature": 0.7, "num_predict": 2000}
        )
        return response.message.content
    except Exception as e:
        return f"Erro: {str(e)}"


# ============================================
# STREAMLIT APP
# ============================================

st.set_page_config(page_title="Loumar - Agentes", page_icon="🤖", layout="wide")

# CSS customizado
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #1a365d, #2c5282);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .step-container {
        display: flex;
        justify-content: space-between;
        margin-bottom: 2rem;
    }
    .step {
        text-align: center;
        flex: 1;
    }
    .step-icon {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .step-active { background: #d69e2e; color: white; }
    .step-done { background: #48bb78; color: white; }
    .step-wait { background: #e2e8f0; color: #718096; }
    .agent-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .result-box {
        background: #f7fafc;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #d69e2e;
        margin: 1rem 0;
    }
    .success { color: #48bb78; }
    .processing { color: #d69e2e; }
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown("""
<div class="main-header">
    <h1>Loumar - Agentes Comerciais</h1>
    <p>Sistema de Propostas Automatizadas</p>
</div>
""", unsafe_allow_html=True)

# ============================================
# SESSAO
# ============================================

if "step" not in st.session_state:
    st.session_state.step = 0
if "dados" not in st.session_state:
    st.session_state.dados = ""
if "diagnostico" not in st.session_state:
    st.session_state.diagnostico = ""
if "estrategia" not in st.session_state:
    st.session_state.estrategia = ""
if "proposta" not in st.session_state:
    st.session_state.proposta = ""
if "html" not in st.session_state:
    st.session_state.html = ""
if "qa" not in st.session_state:
    st.session_state.qa = ""
if "whatsapp" not in st.session_state:
    st.session_state.whatsapp = ""

# ============================================
# STEP INDICATOR
# ============================================

cols = st.columns(len(NIVEIS))
for i, nivel in enumerate(NIVEIS):
    with cols[i]:
        if i < st.session_state.step:
            status_class = "step-done"
            icon = "✓"
        elif i == st.session_state.step:
            status_class = "step-active"
            icon = nivel["icon"]
        else:
            status_class = "step-wait"
            icon = nivel["icon"]
        
        st.markdown(f"""
        <div class="step">
            <div class="step-icon {status_class}">{icon}</div>
            <small>{nivel["nome"]}</small>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ============================================
# ETAPA 0: DADOS DO CLIENTE
# ============================================

if st.session_state.step == 0:
    st.markdown("### 📥 Dados do Cliente")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.session_state.dados = st.text_area(
            "Cole as informacoes do cliente:",
            height=300,
            placeholder="""Exemplo:
Nome: Restaurante Bela Vista
Segmento: Alimentacao/Gastronomia
Localizacao: Av. Brasil, Centro - Foz do Iguacu
Faturamento: R$ 80-100k/mes
Problema: Preciso de mais visibilidade para turistas
Objetivo: Aumentar faturamento em 30%
Orcamento: R$ 3.000/mês
Tempo: 6 meses"""
        )
    
    with col2:
        st.markdown("### Dicas")
        st.markdown("""
        - **Segmento**: Restaurante, Loja, Hotel, Agencia...
        - **Problema**: O que ele quer resolver?
        - **Objetivo**: Meta com numeros
        - **Orcamento**: O que ele pode investir
        """)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Iniciar Analise", use_container_width=True):
            if st.session_state.dados.strip():
                st.session_state.step = 1
                st.rerun()
            else:
                st.warning("Digite os dados do cliente")

# ============================================
# ETAPA 1: DIAGNOSTICO (SDR)
# ============================================

elif st.session_state.step == 1:
    st.markdown("### 🔍 Agente SDR - Diagnostico")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_sdr"):
            st.session_state.diagnostico = ""
    
    if not st.session_state.diagnostico:
        with st.spinner("🤖 Agente SDR processando..."):
            st.session_state.diagnostico = rodar_agente("SDR", st.session_state.dados)
            st.rerun()
    
    with col1:
        st.markdown("#### Diagnostico Gerado:")
        st.markdown(f"""
        <div class="result-box">
            {st.session_state.diagnostico}
        </div>
        """, unsafe_allow_html=True)
        
        st.session_state.diagnostico = st.text_area(
            "Editar diagnostico:",
            value=st.session_state.diagnostico,
            height=300
        )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 0
            st.rerun()
    with col2:
        if st.button("Continuar para Estrategia ➡️", use_container_width=True):
            st.session_state.step = 2
            st.rerun()

# ============================================
# ETAPA 2: ESTRATEGIA
# ============================================

elif st.session_state.step == 2:
    st.markdown("### 📊 Agente Estrategista")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_estr"):
            st.session_state.estrategia = ""
    
    if not st.session_state.estrategia:
        with st.spinner("🤖 Agente Estrategista processando..."):
            st.session_state.estrategia = rodar_agente("Estrategista", st.session_state.diagnostico)
            st.rerun()
    
    with col1:
        st.markdown("#### Estrategia Gerada:")
        st.markdown(f"""
        <div class="result-box">
            {st.session_state.estrategia}
        </div>
        """, unsafe_allow_html=True)
        
        st.session_state.estrategia = st.text_area(
            "Editar estrategia:",
            value=st.session_state.estrategia,
            height=300
        )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 1
            st.rerun()
    with col2:
        if st.button("Continuar para Proposta ➡️", use_container_width=True):
            st.session_state.step = 3
            st.rerun()

# ============================================
# ETAPA 3: PROPOSTA (COPYWRITER)
# ============================================

elif st.session_state.step == 3:
    st.markdown("### ✍️ Agente Copywriter - Proposta")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_prop"):
            st.session_state.proposta = ""
    
    if not st.session_state.proposta:
        with st.spinner("🤖 Agente Copywriter processando..."):
            st.session_state.proposta = rodar_agente("Copywriter", st.session_state.estrategia)
            st.rerun()
    
    with col1:
        st.markdown("#### Proposta Gerada:")
        st.text_area(
            "Editar proposta:",
            value=st.session_state.proposta,
            height=400
        )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 2
            st.rerun()
    with col2:
        if st.button("Continuar para HTML ➡️", use_container_width=True):
            st.session_state.step = 4
            st.rerun()

# ============================================
# ETAPA 4: HTML
# ============================================

elif st.session_state.step == 4:
    st.markdown("### 🎨 Agente Formatador - HTML")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_html"):
            st.session_state.html = ""
    
    if not st.session_state.html:
        with st.spinner("🤖 Agente Formatador processando..."):
            st.session_state.html = rodar_agente("HTML", st.session_state.proposta)
            st.rerun()
    
    with col1:
        st.markdown("#### HTML Gerado:")
        st.code(st.session_state.html[:2000] + "...", language="html")
        
        st.download_button(
            "📥 Baixar HTML Completo",
            st.session_state.html,
            file_name="proposta.html"
        )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 3
            st.rerun()
    with col2:
        if st.button("Continuar para Validacao ➡️", use_container_width=True):
            st.session_state.step = 5
            st.rerun()

# ============================================
# ETAPA 5: VALIDACAO (QA)
# ============================================

elif st.session_state.step == 5:
    st.markdown("### ✅ Agente QA - Validacao")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_qa"):
            st.session_state.qa = ""
    
    if not st.session_state.qa:
        with st.spinner("🤖 Agente QA processando..."):
            st.session_state.qa = rodar_agente("QA", st.session_state.proposta)
            st.rerun()
    
    with col1:
        st.markdown("#### Validacao:")
        st.markdown(f"""
        <div class="result-box">
            {st.session_state.qa}
        </div>
        """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 4
            st.rerun()
    with col2:
        if st.button("Continuar para WhatsApp ➡️", use_container_width=True):
            st.session_state.step = 6
            st.rerun()

# ============================================
# ETAPA 6: WHATSAPP (CLOSER)
# ============================================

elif st.session_state.step == 6:
    st.markdown("### 📱 Agente Closer - Mensagens WhatsApp")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_wa"):
            st.session_state.whatsapp = ""
    
    if not st.session_state.whatsapp:
        with st.spinner("🤖 Agente Closer processando..."):
            st.session_state.whatsapp = rodar_agente("Closer", st.session_state.proposta)
            st.rerun()
    
    with col1:
        st.markdown("#### Mensagens Geradas:")
        st.markdown(f"""
        <div class="result-box">
            {st.session_state.whatsapp}
        </div>
        """, unsafe_allow_html=True)
        
        # Copiar para clipboard
        st.text_area(
            "Copiar mensagens:",
            value=st.session_state.whatsapp,
            height=200
        )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 5
            st.rerun()
    with col2:
        if st.button("✅ Finalizar / Novo Cliente", use_container_width=True):
            # Limpar tudo
            st.session_state.step = 0
            st.session_state.dados = ""
            st.session_state.diagnostico = ""
            st.session_state.estrategia = ""
            st.session_state.proposta = ""
            st.session_state.html = ""
            st.session_state.qa = ""
            st.session_state.whatsapp = ""
            st.rerun()

# FOOTER
st.markdown("---")
st.caption("Loumar - Sistema de Agentes Comerciais | Powered by Ollama")