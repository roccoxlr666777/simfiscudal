import streamlit as st
import datetime
import random

# ==========================================
# 1. CONFIGURACIÓN Y ESTILO ELEGANTE
# ==========================================
st.set_page_config(page_title="Simulador Fiscal UDAL", page_icon="⚖️", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #f8f9fa; }
    h1, h2, h3 { color: #1a252f !important; font-family: 'Times New Roman', serif; }
    
    .fundamento {
        color: #880808;
        border-bottom: 2px dotted #880808;
        cursor: help;
        font-weight: bold;
        transition: 0.3s;
    }
    .fundamento:hover { color: #002366; background-color: #f2f2f2; }
    
    .documento-sat {
        background-color: white;
        padding: 30px;
        border: 1px solid #ccc;
        border-top: 8px solid #880808;
        box-shadow: 5px 5px 15px rgba(0,0,0,0.1);
        font-family: 'Courier New', monospace;
        color: #333;
        margin-top: 15px;
    }
    .cfdi-header { border-bottom: 2px solid #880808; padding-bottom: 10px; margin-bottom: 20px; }
    .alerta-buzon { border-left: 5px solid #f2a900; background-color: #fff9e6; padding: 15px; margin: 10px 0; }
    .acuse-sat { border: 2px dashed #27ae60; padding: 20px; text-align: center; background-color: #f0fdf4; margin-top: 20px; }
    .carta-invitacion { border: 2px solid #c0392b; padding: 25px; background-color: #fff; font-family: Arial, sans-serif; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. ENCABEZADO
# ==========================================
st.markdown("""
<div style='background-color: #ffffff; padding: 20px; border-radius: 5px; border-left: 8px solid #1a252f; box-shadow: 0px 4px 6px rgba(0,0,0,0.05); margin-bottom: 20px;'>
    <h1 style='margin: 0;'>⚖️ Clínica de Derecho Fiscal y Tributario</h1>
    <p style='margin: 0; font-size: 1.1rem; color: #555;'>Laboratorio Práctico: Obligaciones, Regímenes, Facultades de Comprobación y Defensa.</p>
</div>
""", unsafe_allow_html=True)

tab_teoria, tab_regimenes, tab_practica, tab_auditoria = st.tabs([
    "📖 Derechos y Obligaciones", 
    "🏢 Regímenes y Deducciones", 
    "💻 Portal Simulado SAT (Trámites)", 
    "🚨 PAE y Facultades de Comprobación"
])

# ==========================================
# TAB 1: DERECHOS Y OBLIGACIONES
# ==========================================
with tab_teoria:
    col_ob, col_der = st.columns(2)
    with col_ob:
        st.markdown("### 📋 Obligaciones del Contribuyente")
        st.info("Pasa el cursor sobre los conceptos subrayados para ver su fundamento legal.")
        st.markdown("""
        1. **Inscripción y Actualización:** Inscribirse al <span class='fundamento' title='Fundamento: Art. 27 del Código Fiscal de la Federación (CFF).'>RFC</span>, solicitar el Certificado de <span class='fundamento' title='Fundamento: Art. 17-D CFF.'>e.firma</span> y señalar un <span class='fundamento' title='Fundamento: Art. 10 CFF.'>Domicilio Fiscal</span>.
        2. **Contacto Electrónico:** Habilitar y mantener actualizado el <span class='fundamento' title='Fundamento: Art. 17-K CFF. Obligatorio para recibir notificaciones.'>Buzón Tributario</span>.
        3. **Facturación:** Expedir <span class='fundamento' title='Comprobante Fiscal Digital por Internet. Fundamento: Art. 29 y 29-A CFF.'>CFDI 4.0</span> por los ingresos.
        4. **Contabilidad:** Llevar y conservar la <span class='fundamento' title='Fundamento: Art. 28 CFF y Art. 33 Reglamento del CFF. Debe conservarse por 5 años (Art. 30 CFF).'>Contabilidad Electrónica</span>.
        5. **Transparencia Avanzada:** Informar sobre el <span class='fundamento' title='Persona física que ejerce el control de una moral. Fundamento: Art. 32-B Ter y 32-B Quáter CFF.'>Beneficiario Controlador</span> y <span class='fundamento' title='Cualquier plan, proyecto o asesoría que genere un beneficio fiscal en México. Fundamento: Título Sexto, Art. 199 CFF.'>Esquemas Reportables</span>.
        """, unsafe_allow_html=True)

    with col_der:
        st.markdown("### 🛡️ Derechos del Contribuyente")
        st.success("Basado en la Ley Federal de los Derechos del Contribuyente (LFDC).")
        st.markdown("""
        * **Derecho a la Información:** A ser asistido por las autoridades fiscales (<span class='fundamento' title='Art. 2, Fracción I, LFDC.'>Art. 2, Fracc. I</span>).
        * **Derecho de Audiencia y Defensa:** A ser escuchado previo a la emisión de un crédito fiscal (<span class='fundamento' title='Art. 2, Fracción X, LFDC.'>Art. 2, Fracc. X</span>).
        * **Corrección Fiscal:** Corregir su situación fiscal durante facultades de comprobación (<span class='fundamento' title='Art. 2, Fracción XIII y Art. 14 LFDC.'>Art. 14 LFDC</span>).
        * **Presunción de Buena Fe:** Las actuaciones se presumen de buena fe (<span class='fundamento' title='Art. 21 LFDC y Art. 68 CFF.'>Art. 21 LFDC</span>).
        """, unsafe_allow_html=True)

# ==========================================
# TAB 2: REGÍMENES
# ==========================================
with tab_regimenes:
    st.markdown("### 🏢 Análisis de Regímenes Fiscales y Deducciones")
    regimen = st.selectbox("Selecciona un Régimen Fiscal:", [
        "Sueldos y Salarios (Personas Físicas)", 
        "Régimen Simplificado de Confianza (RESICO - Físicas)", 
        "Actividades Empresariales y Profesionales",
        "Personas Morales (Régimen General)"
    ])
    
    col_reg1, col_reg2 = st.columns(2)
    if "Sueldos" in regimen:
        with col_reg1: st.warning("**Obligaciones:**\n- Proporcionar datos al empleador para RFC.\n- Presentar Anual si gana +$400k.")
        with col_reg2: st.success("**Deducciones Personales (Anual - Art. 151 LISR):**\n- Gastos médicos.\n- Intereses hipotecarios.\n- Colegiaturas.")
    elif "RESICO" in regimen:
        with col_reg1: st.warning("**Obligaciones:**\n- Límite de ingresos: $3.5 millones.\n- Tasa ISR del 1% al 2.5%.")
        with col_reg2: st.error("**Deducciones:**\nEn RESICO **NO** existen deducciones para ISR. Sí se requieren CFDI de gastos para acreditar IVA.")
    elif "Empresariales" in regimen:
        with col_reg1: st.warning("**Obligaciones:**\n- Contabilidad electrónica.\n- Presentar DIOT.")
        with col_reg2: st.success("**Deducciones (Art. 103 LISR):**\n- Estrictamente indispensables (mercancía, luz, IMSS).")
    else:
        with col_reg1: st.warning("**Obligaciones:**\n- Calcular Coeficiente de Utilidad.\n- Retener impuestos a trabajadores.")
        with col_reg2: st.success("**Deducciones (Art. 25 LISR):**\n- Costo de lo vendido.\n- Pérdidas por caso fortuito.")

# ==========================================
# TAB 3: PORTAL SAT (LA NUEVA MAGIA INTERACTIVA)
# ==========================================
with tab_practica:
    st.markdown("### 💻 Portal Transaccional Simulado")
    st.write("Realiza los trámites fiscales paso a paso.")
    
    tramite_sel = st.selectbox("Selecciona el trámite a realizar:", [
        "1. Obtención de e.firma (Firma Electrónica)",
        "2. Generación de Constancia de Situación Fiscal (CIF)",
        "3. Presentación de Declaración de Impuestos",
        "4. Revisión de Buzón: Carta Invitación (Discrepancia)",
        "5. Emisión de CFDI 4.0"
    ])
    
    st.markdown("---")
    
    # --- 1. E.FIRMA ---
    if "e.firma" in tramite_sel:
        st.markdown("#### Trámite de e.firma (Presencial en ALSC)")
        st.write("Para generar el certificado, el contribuyente debe cumplir con la recolección de datos biométricos (Art. 17-D CFF).")
        
        c1, c2 = st.columns(2)
        with c1:
            ine = st.checkbox("Identificación Oficial Presentada")
            usb = st.checkbox("Memoria USB limpia insertada")
            huellas = st.checkbox("Captura de 10 huellas dactilares e iris")
        with c2:
            rfc_input = st.text_input("Ingresa el RFC a certificar:")
            pwd_firma = st.text_input("Crea una contraseña para la llave privada:", type="password")
            
        if st.button("Generar Certificados Digitales"):
            if ine and usb and huellas and rfc_input and pwd_firma:
                st.success("✅ ¡Trámite exitoso! Los archivos se han guardado en tu 'USB'.")
                st.code(f"""
Archivos generados para {rfc_input}:
1. {rfc_input}_2026.cer (Certificado Público - Vigencia 4 años)
2. {rfc_input}_2026.key (Llave Privada - ¡NO COMPARTIR!)
Contraseña: **** (Encriptada)
                """, language="text")
                st.caption("Nota Legal: La e.firma produce los mismos efectos jurídicos que la firma autógrafa (Art. 17-F CFF).")
            else:
                st.error("❌ Faltan requisitos. Asegúrate de marcar las casillas biométricas e ingresar RFC y contraseña.")

    # --- 2. CIF ---
    elif "CIF" in tramite_sel:
        st.markdown("#### Generador de Constancia de Situación Fiscal")
        rfc_cif = st.text_input("Ingresa el RFC para emitir la constancia:")
        
        if st.button("Generar CIF"):
            if rfc_cif:
                st.markdown(f"""
                <div class='documento-sat'>
                    <h3 style='color: #880808; margin:0;'>CÉDULA DE IDENTIFICACIÓN FISCAL</h3>
                    <p><b>Registro Federal de Contribuyentes:</b> {rfc_cif.upper()}</p>
                    <hr>
                    <h4>Datos de Ubicación</h4>
                    <p><b>Estatus en el Padrón:</b> <span style='color:green; font-weight:bold;'>ACTIVO - LOCALIZADO</span> <span class='fundamento' title='Un estatus de NO LOCALIZADO puede detonar la restricción del Certificado de Sello Digital (Art. 17-H Bis CFF).'>ℹ️</span></p>
                    <hr>
                    <h4>Actividades Económicas y Obligaciones</h4>
                    <ul><li><b>Régimen:</b> 612 - Personas Físicas con Actividades Empresariales.</li></ul>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.warning("Ingresa un RFC para continuar.")

    # --- 3. DECLARACIÓN SIMULADA ---
    elif "Declaración" in tramite_sel:
        st.markdown("#### Presentación de Declaración Mensual (Actividad Empresarial)")
        st.write("Calcula tu base gravable. Recuerda que los ingresos y deducciones deben estar amparados por un CFDI.")
        
        col_d1, col_d2 = st.columns(2)
        with col_d1:
            ingresos = st.number_input("Total de Ingresos Facturados y Cobrados ($):", min_value=0, value=50000)
        with col_d2:
            deducciones = st.number_input("Total de Gastos Estrictamente Indispensables ($):", min_value=0, value=30000)
            
        base_gravable = ingresos - deducciones
        st.write(f"**Base Gravable (Utilidad):** ${base_gravable:,.2f}")
        
        # Simulación de tarifa (ficticia plana del 20% para el ejemplo práctico)
        impuesto = base_gravable * 0.20 if base_gravable > 0 else 0
        
        if st.button("Firmar y Enviar Declaración al SAT"):
            st.markdown(f"""
            <div class='acuse-sat'>
                <h3 style='color: #27ae60; margin:0;'>✅ ACUSE DE RECIBO</h3>
                <p><b>Declaración Normal - Ejercicio 2026</b></p>
                <h2>ISR a Cargo: ${impuesto:,.2f} MXN</h2>
                <p><b>Cadena Original:</b> ||1.1|FECHA:{datetime.date.today()}|ING:{ingresos}|DED:{deducciones}|IMP:{impuesto}||</p>
                <p><small>Línea de captura válida para pago en ventanilla bancaria o portal SPEI.</small></p>
            </div>
            """, unsafe_allow_html=True)

    # --- 4. CARTA INVITACIÓN (VIGILANCIA PROFUNDA) ---
    elif "Invitación" in tramite_sel:
        st.markdown("#### Visualizador del Buzón Tributario")
        if st.button("Abrir Notificación Pendiente"):
            st.markdown("""
            <div class='carta-invitacion'>
                <div style='text-align: right;'><img src='https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Logo_de_la_Secretar%C3%ADa_de_Hacienda_y_Cr%C3%A9dito_P%C3%BAblico_%28M%C3%A9xico%29.svg/1200px-Logo_de_la_Secretar%C3%ADa_de_Hacienda_y_Cr%C3%A9dito_P%C3%BAblico_%28M%C3%A9xico%29.svg.png' width='150'></div>
                <h3 style='color: #c0392b; text-align: center;'>CARTA INVITACIÓN - PROGRAMA DE VIGILANCIA PROFUNDA</h3>
                <p><b>Asunto:</b> Presunta Discrepancia Fiscal (Art. 91 LISR).</p>
                <p>Estimado Contribuyente,</p>
                <p>Esta Autoridad Fiscal, en el ejercicio de sus facultades de gestión y derivado del cruce de información con el Sistema Financiero, ha detectado una presunta omisión en el pago de sus impuestos correspondiente al Ejercicio Fiscal 2025.</p>
                <table style='width:100%; border: 1px solid black; border-collapse: collapse; text-align: center; margin-bottom: 15px;'>
                    <tr style='background-color:#eee;'><th>Ingresos Declarados en CFDI</th><th>Depósitos Bancarios Detectados</th><th>Diferencia Presunta</th></tr>
                    <tr><td>$120,000.00 MXN</td><td style='color:red;'>$450,000.00 MXN</td><td style='font-weight:bold;'>$330,000.00 MXN</td></tr>
                </table>
                <p>Se le invita a regularizar su situación fiscal presentando sus declaraciones complementarias en un plazo no mayor a <b>10 días hábiles</b>. De hacer caso omiso, el SAT podrá iniciar el ejercicio formal de sus facultades de comprobación (Visita Domiciliaria o Revisión de Gabinete) establecidas en el Art. 42 del CFF.</p>
                <p><small><i>Este documento es de carácter informativo y no constituye una resolución definitiva que determine créditos fiscales.</i></small></p>
            </div>
            """, unsafe_allow_html=True)

    # --- 5. CFDI ---
    elif "CFDI" in tramite_sel:
         st.markdown("""
        <div class='documento-sat'>
            <div class='cfdi-header'>
                <h3 style='color: #880808; margin:0;'>FACTURA ELECTRÓNICA (CFDI 4.0)</h3>
                <small>Folio Fiscal (UUID): 8A5B9C... | Efecto: I - Ingreso</small>
            </div>
            <b>EMISOR:</b> BUFETE JURIDICO SC (Régimen: 601)<br>
            <b>RECEPTOR:</b> CLIENTE S.A. DE C.V.<br>
            <b>Uso CFDI:</b> G03 - Gastos en general.<br>
            <hr>
            <table style='width:100%; text-align:left;'>
                <tr><th>ClaveProdServ</th><th>Concepto</th><th>Importe</th><th>Impuesto Trasladado</th></tr>
                <tr><td>80121600</td><td>Servicios de Asesoría Legal</td><td>$10,000.00</td><td>IVA (16%): $1,600.00</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# TAB 4: AUDITORÍA Y PAE
# ==========================================
with tab_auditoria:
    st.markdown("### 🚨 Infracciones, Evasión y el PAE")
    
    col_d1, col_d2, col_d3 = st.columns(3)
    with col_d1: st.error("**Discrepancia Fiscal (Art. 91 LISR)**\nGastos, inversiones o depósitos bancarios superiores a los ingresos declarados.")
    with col_d2: st.warning("**Elusión Fiscal (Esquemas)**\nUso de vacíos legales. Obliga a reportar *Esquemas Reportables* (Art. 199 CFF).")
    with col_d3: st.error("**Defraudación Fiscal (Art. 108 CFF)**\nUso de engaños. **Ejemplo grave:** Compra de facturas falsas (EFOS, Art. 69-B CFF).")

    st.markdown("---")
    st.markdown("#### El Procedimiento Administrativo de Ejecución (PAE)")
    st.write("Mecanismo del SAT para exigir el cobro forzoso de un crédito fiscal firme.")
    st.markdown("""
    <div style='display: flex; justify-content: space-between; text-align: center; background-color: #ffffff; padding: 20px; border-radius: 10px; border: 1px solid #ccc;'>
        <div style='width: 18%;'><b>1. Mandamiento</b><br><small>Orden de cobro.</small></div><div style='width: 2%; color: #880808;'><b>➔</b></div>
        <div style='width: 18%;'><b>2. Requerimiento</b><br><small>Se exige el pago.</small></div><div style='width: 2%; color: #880808;'><b>➔</b></div>
        <div style='width: 18%;'><b>3. Embargo</b><br><small>Aseguramiento de bienes.</small></div><div style='width: 2%; color: #880808;'><b>➔</b></div>
        <div style='width: 18%;'><b>4. Avalúo</b><br><small>Valoración de bienes.</small></div><div style='width: 2%; color: #880808;'><b>➔</b></div>
        <div style='width: 18%; color: #880808;'><b>5. Remate</b><br><small>Subasta pública.</small></div>
    </div>
    """, unsafe_allow_html=True)