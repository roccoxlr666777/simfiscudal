import streamlit as st
import datetime

# ==========================================
# 1. CONFIGURACIÓN Y ESTILO ELEGANTE
# ==========================================
st.set_page_config(page_title="Simulador Fiscal UDAL", page_icon="⚖️", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #f8f9fa; }
    h1, h2, h3, h4 { color: #1a252f !important; font-family: 'Times New Roman', serif; }
    
    /* TOOLTIPS CSS NATIVOS (100% Funcionales) */
    .tooltip-legal {
        position: relative;
        display: inline-block;
        color: #880808;
        border-bottom: 2px dotted #880808;
        cursor: pointer;
        font-weight: bold;
    }
    .tooltip-legal .tooltiptext {
        visibility: hidden;
        width: 300px;
        background-color: #1a252f;
        color: #fff;
        text-align: center;
        border-radius: 8px;
        padding: 12px;
        position: absolute;
        z-index: 1;
        bottom: 130%;
        left: 50%;
        margin-left: -150px;
        opacity: 0;
        transition: opacity 0.3s;
        font-size: 0.9rem;
        font-weight: normal;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
        font-family: 'Open Sans', sans-serif;
    }
    .tooltip-legal .tooltiptext::after {
        content: "";
        position: absolute;
        top: 100%;
        left: 50%;
        margin-left: -5px;
        border-width: 5px;
        border-style: solid;
        border-color: #1a252f transparent transparent transparent;
    }
    .tooltip-legal:hover .tooltiptext { visibility: visible; opacity: 1; }
    
    .documento-sat { background-color: white; padding: 30px; border: 1px solid #ccc; border-top: 8px solid #880808; box-shadow: 5px 5px 15px rgba(0,0,0,0.1); font-family: 'Courier New', monospace; color: #333; margin-top: 15px; }
    .acuse-sat { border: 2px dashed #27ae60; padding: 20px; text-align: center; background-color: #f0fdf4; margin-top: 20px; }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
<div style='background-color: #ffffff; padding: 20px; border-radius: 5px; border-left: 8px solid #1a252f; box-shadow: 0px 4px 6px rgba(0,0,0,0.05); margin-bottom: 20px;'>
    <h1 style='margin: 0;'>⚖️ Clínica de Derecho Fiscal y Tributario</h1>
    <p style='margin: 0; font-size: 1.1rem; color: #555;'>Laboratorio Práctico UDAL: CFF, LISR, Regímenes, Trámites y Defensa.</p>
</div>
""", unsafe_allow_html=True)

tab_teoria, tab_regimenes, tab_practica, tab_auditoria = st.tabs([
    "📖 Ley, Derechos y Obligaciones", 
    "🏢 Regímenes y Deducciones por Giro", 
    "💻 Portal Simulado SAT (Trámites y Descargas)", 
    "🚨 Simulador del PAE y Auditoría"
])

# ==========================================
# TAB 1: DERECHOS Y OBLIGACIONES (AMBAS PARTES)
# ==========================================
with tab_teoria:
    st.markdown("### ⚖️ La Balanza Fiscal: Contribuyente vs. Autoridad")
    st.write("Pasa el cursor sobre las palabras subrayadas para leer el fundamento legal.")
    
    col_c, col_a = st.columns(2)
    
    # --- CONTRIBUYENTE ---
    with col_c:
        st.markdown("<div style='background-color: #fff; padding: 20px; border-top: 5px solid #27ae60; border-radius: 8px; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
        st.markdown("#### 🧑‍💼 El Contribuyente")
        
        st.markdown("**1. Principales Obligaciones:**")
        st.markdown("""
        * <b>Inscripción:</b> Tramitar <div class="tooltip-legal">RFC y e.firma<span class="tooltiptext">Art. 27 y 17-D CFF. Obligatorio para mayores de 18 años.</span></div>.
        * <b>Facturación:</b> Emitir <div class="tooltip-legal">CFDI 4.0<span class="tooltiptext">Art. 29 y 29-A CFF. Deben expedirse por los ingresos percibidos o retenciones efectuadas.</span></div>.
        * <b>Contabilidad:</b> Llevar <div class="tooltip-legal">Contabilidad Electrónica<span class="tooltiptext">Art. 28 CFF. Se debe conservar por 5 años en el Domicilio Fiscal.</span></div>.
        * <b>Declarar y Pagar:</b> Presentar <div class="tooltip-legal">Pagos Provisionales y Anuales<span class="tooltiptext">Día 17 de cada mes (Provisionales). Abril para Anual de Físicas (Art. 150 LISR).</span></div>.
        * <b>Transparencia:</b> Informar el <div class="tooltip-legal">Beneficiario Controlador<span class="tooltiptext">Art. 32-B Ter CFF. Persona física que realmente controla la sociedad.</span></div>.
        """, unsafe_allow_html=True)
        
        st.markdown("**2. Principales Derechos (LFDC):**")
        st.markdown("""
        * <b>Información:</b> Asistencia gratuita de la autoridad (<div class="tooltip-legal">Art. 2 LFDC<span class="tooltiptext">Derecho a ser informado de sus derechos al inicio de cualquier facultad de comprobación.</span></div>).
        * <b>Devoluciones:</b> Recibir saldos a favor (<div class="tooltip-legal">Art. 22 CFF<span class="tooltiptext">La autoridad tiene 40 días hábiles para efectuar la devolución tras la solicitud.</span></div>).
        * <b>Defensa:</b> Ser escuchado antes de un crédito fiscal y presunción de <div class="tooltip-legal">Buena Fe<span class="tooltiptext">Art. 21 LFDC. Corresponde a la autoridad probar la evasión.</span></div>.
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # --- AUTORIDAD ---
    with col_a:
        st.markdown("<div style='background-color: #fff; padding: 20px; border-top: 5px solid #880808; border-radius: 8px; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
        st.markdown("#### 🏛️ La Autoridad Fiscal (SAT)")
        
        st.markdown("**1. Obligaciones de la Autoridad:**")
        st.markdown("""
        * <b>Asistencia:</b> Proporcionar ayuda gratuita, publicar resoluciones y criterios claros (<div class="tooltip-legal">Art. 33 CFF<span class="tooltiptext">Facilitar el cumplimiento mediante módulos, tutoriales y resoluciones misceláneas.</span></div>).
        * <b>Resolución:</b> Dictar resolución a las peticiones en <div class="tooltip-legal">Plazo Legal<span class="tooltiptext">Art. 37 CFF (Negativa Ficta). Si en 3 meses no responde, se considera negada.</span></div>.
        * <b>Notificaciones Válidas:</b> Realizar las notificaciones con estricto apego al <div class="tooltip-legal">Procedimiento Legal<span class="tooltiptext">Art. 134 CFF. Principalmente vía Buzón Tributario o personalmente.</span></div>.
        """, unsafe_allow_html=True)

        st.markdown("**2. Facultades y Derechos (Prerrogativas):**")
        st.markdown("""
        * <b>Gestión y Cobro:</b> Determinar <div class="tooltip-legal">Créditos Fiscales<span class="tooltiptext">Art. 65 CFF. Exigir el pago de impuestos omitidos, actualizaciones y multas.</span></div>.
        * <b>Comprobación:</b> Ejercer facultades de auditoría (<div class="tooltip-legal">Art. 42 CFF<span class="tooltiptext">Visitas Domiciliarias, Revisiones de Gabinete y Revisiones Electrónicas.</span></div>).
        * <b>Determinación Presuntiva:</b> Calcular ingresos presuntos si el contribuyente no lleva contabilidad (<div class="tooltip-legal">Art. 55 CFF<span class="tooltiptext">Cuando el contribuyente se opone a la revisión o altera sus registros contables.</span></div>).
        * <b>Aseguramiento:</b> Inmovilizar <div class="tooltip-legal">Cuentas Bancarias<span class="tooltiptext">Art. 156-Bis CFF. Embargo precautorio cuando hay riesgo de fuga.</span></div>.
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# TAB 2: REGÍMENES Y PROFESIONES
# ==========================================
with tab_regimenes:
    st.markdown("### 🏢 Casos Prácticos: Deducciones por Profesión/Giro")
    st.write("La regla de oro del Art. 25 y 103 de la LISR es que los gastos sean **'estrictamente indispensables'** para los fines de la actividad.")
    
    giro = st.selectbox("Selecciona un giro comercial/profesional para ver ejemplos específicos:", [
        "1. Abogados / Despachos Jurídicos",
        "2. Médicos y Consultorios Clínicos",
        "3. Escuelas Privadas / Colegios",
        "4. Arquitectos / Constructoras"
    ])
    
    st.markdown("---")
    c_giro1, c_giro2 = st.columns(2)
    
    if "Abogados" in giro:
        with c_giro1: st.success("✅ **Sí Deducible (Estrictamente Indispensable):**\n- Suscripciones a bases de datos jurídicas (vLex, Tirant).\n- Libros, códigos y papelería.\n- Pago de honorarios a notarios o peritos.\n- Software de gestión de expedientes.\n- Arrendamiento del despacho y servicios (luz, internet).")
        with c_giro2: st.error("❌ **No Deducible (Rechazado en Auditoría):**\n- Trajes y ropa ejecutiva (El SAT considera que no es uniforme obligatorio, sino ropa de uso diario).\n- Comidas en restaurantes que no cumplan requisitos de viáticos (a menos de 50km del despacho).\n- Multas de tránsito personales.")
    elif "Médicos" in giro:
        with c_giro1: st.success("✅ **Sí Deducible:**\n- Instrumental médico, jeringas, gasas.\n- Batas y uniformes quirúrgicos clínicos.\n- Cuotas a Colegios Médicos.\n- Viajes a Congresos Médicos (Vuelos, hotel facturado como viático).\n- Arrendamiento del consultorio y equipo especializado (Leasing).")
        with c_giro2: st.error("❌ **No Deducible:**\n- Supermercado o despensa para el hogar.\n- Compra de medicamentos para uso personal del médico.\n- Mensualidad de gimnasios o clubes deportivos (Incluso si argumenta 'imagen y salud').")
    elif "Escuelas" in giro:
        with c_giro1: st.success("✅ **Sí Deducible:**\n- Nómina de docentes (CFDI de nómina y cuotas IMSS).\n- Material didáctico, proyectores, computadoras.\n- Mantenimiento y limpieza de las instalaciones.\n- Publicidad (Meta Ads, Espectaculares) para captar alumnos.")
        with c_giro2: st.error("❌ **No Deducible:**\n- Gastos personales del director o dueño pagados con cuenta de la escuela.\n- Obsequios o regalos costosos a servidores públicos o supervisores de la SEP.")
    elif "Arquitectos" in giro:
        with c_giro1: st.success("✅ **Sí Deducible:**\n- Licencias de software (AutoCAD, Revit).\n- Equipo de seguridad (Cascos, botas de acero).\n- Materiales de construcción (Si facturan obra material).\n- Subcontratación de ingenieros calculistas (Honorarios).")
        with c_giro2: st.error("❌ **No Deducible:**\n- Compra de terrenos residenciales para uso personal del arquitecto.\n- Remodelación de la casa propia del arquitecto (discrepancia fiscal).")

# ==========================================
# TAB 3: PORTAL PRÁCTICO (CUESTIONARIO Y DESCARGAS)
# ==========================================
with tab_practica:
    st.markdown("### 💻 Simulador de Trámites y Documentos SAT")
    tramite_sel = st.selectbox("Selecciona el módulo a simular:", [
        "1. Inscripción al RFC (Cuestionario de Actividades)",
        "2. Generación de CIF (Descargable)",
        "3. Facturación Electrónica CFDI (Descargable)",
        "4. Declaración Mensual con Acuse (Descargable)"
    ])
    st.markdown("---")
    
    # --- 1. CUESTIONARIO RFC ---
    if "Inscripción" in tramite_sel:
        st.markdown("#### Cuestionario de Actividades Económicas y Obligaciones")
        st.write("Simulación del algoritmo del SAT para determinar el régimen de una Persona Física.")
        
        q1 = st.radio("1. ¿Eres asalariado (tienes un patrón que te paga nómina)?", ["Sí", "No"], horizontal=True)
        q2 = st.radio("2. ¿Prestas servicios profesionales de manera independiente (tienes título profesional)?", ["Sí", "No"], horizontal=True)
        q3 = st.radio("3. ¿Tienes un negocio comercial (vendes bienes, taller, tienda, restaurante)?", ["Sí", "No"], horizontal=True)
        q4 = st.radio("4. ¿Tus ingresos anuales proyectados superan los $3.5 millones de pesos?", ["Sí", "No"], horizontal=True)
        
        if st.button("Determinar Régimen Fiscal", type="primary"):
            st.markdown("#### ⚖️ Resolución del SAT:")
            if q4 == "Sí":
                st.error("Por tu nivel de ingresos (>$3.5M), **NO** puedes ser RESICO. Quedas inscrito en el **Régimen de Actividades Empresariales y Profesionales**.")
            elif q1 == "Sí" and q2 == "No" and q3 == "No":
                st.success("Quedas inscrito exclusivamente en el **Régimen de Sueldos y Salarios**.")
            elif q2 == "Sí" or q3 == "Sí":
                st.success("¡Felicidades! Cumples los requisitos para inscribirte en el **Régimen Simplificado de Confianza (RESICO)**, gozando de tasas reducidas de ISR (1% a 2.5%).")
            else:
                st.warning("Sin Actividad Económica. Solo inscripción básica.")

    # --- 2. CIF DESCARGABLE ---
    elif "CIF" in tramite_sel:
        st.markdown("#### Descarga de Cédula de Identificación Fiscal")
        rfc_cif = st.text_input("Ingresa el RFC:")
        if rfc_cif:
            texto_cif = f"""=================================
CEDULA DE IDENTIFICACION FISCAL
=================================
RFC: {rfc_cif.upper()}
ESTATUS: ACTIVO - LOCALIZADO
REGIMEN: ACTIVIDAD EMPRESARIAL
FECHA IMPRESION: {datetime.date.today()}
================================="""
            st.code(texto_cif)
            st.download_button("📥 Descargar Constancia (TXT)", data=texto_cif, file_name=f"CIF_{rfc_cif}.txt")

    # --- 3. CFDI DESCARGABLE ---
    elif "CFDI" in tramite_sel:
        st.markdown("#### Generador de Facturas 4.0")
        receptor = st.text_input("Nombre / RFC del Receptor:")
        concepto = st.text_input("Concepto o Servicio Facturado:")
        monto = st.number_input("Monto ($):", min_value=0.0, value=1000.0)
        
        if st.button("Timbrar Factura"):
            iva = monto * 0.16
            total = monto + iva
            texto_cfdi = f"""=================================
FACTURA CFDI 4.0 - UUID: 8A5B-9C21-DF34
=================================
RECEPTOR: {receptor}
CONCEPTO: {concepto}
=================================
SUBTOTAL: ${monto:,.2f}
IVA (16%): ${iva:,.2f}
TOTAL:    ${total:,.2f}
=================================
SELLO DIGITAL: XyZ123...
================================="""
            st.code(texto_cfdi)
            st.download_button("📥 Descargar Factura Electrónica (TXT)", data=texto_cfdi, file_name="CFDI_40.txt")

    # --- 4. DECLARACIÓN DESCARGABLE ---
    elif "Declaración" in tramite_sel:
        st.markdown("#### Declaración y Acuse de Recibo")
        ing = st.number_input("Ingresos del mes ($):", value=50000)
        gas = st.number_input("Gastos deducibles ($):", value=30000)
        impuesto = (ing - gas) * 0.30 if (ing - gas) > 0 else 0
        
        if st.button("Presentar Declaración"):
            texto_acuse = f"""=================================
ACUSE DE RECIBO - SAT
=================================
TIPO: NORMAL MENSAL
BASE GRAVABLE: ${(ing-gas):,.2f}
ISR A CARGO:   ${impuesto:,.2f}
=================================
LINEA DE CAPTURA: 0987654321
PAGAR ANTES DE: {datetime.date.today() + datetime.timedelta(days=10)}
================================="""
            st.markdown(f"<div class='acuse-sat'><h3>ISR A CARGO: ${impuesto:,.2f}</h3><p>Línea de captura generada exitosamente.</p></div>", unsafe_allow_html=True)
            st.download_button("📥 Descargar Acuse Oficial (TXT)", data=texto_acuse, file_name="Acuse_SAT.txt")

# ==========================================
# TAB 4: SIMULADOR INTERACTIVO DEL PAE
# ==========================================
with tab_auditoria:
    st.markdown("### 🚨 El Procedimiento Administrativo de Ejecución (PAE)")
    st.write("Acompaña a un contribuyente moroso a través de las etapas del cobro coactivo del Estado (Arts. 145 al 196 del CFF).")
    
    paso_pae = st.select_slider(
        "Mueve el deslizador para avanzar en la línea de tiempo del PAE:",
        options=["1. Mandamiento", "2. Requerimiento", "3. Embargo", "4. Avalúo", "5. Remate"]
    )
    
    st.markdown("---")
    if paso_pae == "1. Mandamiento":
        st.error("📄 **Etapa 1: Mandamiento de Ejecución (Fundamentación y Motivación)**")
        st.write("La autoridad tributaria emite un documento oficial (ordenado por el Jefe de la Oficina Ejecutora). En este documento se detalla que existe un crédito fiscal firme que no fue pagado por el contribuyente en el plazo de 30 días.")
        st.info("💡 *Acción Legal del Contribuyente:* Aquí aún podría intentar interponer un Recurso de Revocación o un Juicio de Nulidad solicitando la suspensión del PAE garantizando el interés fiscal.")
    
    elif paso_pae == "2. Requerimiento":
        st.error("🗣️ **Etapa 2: Requerimiento de Pago (In Situ)**")
        st.write("El notificador-ejecutor del SAT se presenta físicamente en el domicilio fiscal. Toca la puerta y exige al contribuyente que en ese momento demuestre que ya pagó el crédito fiscal.")
        st.warning("⚠️ *Realidad Práctica:* Si el contribuyente no demuestra el pago en ese instante, el ejecutor levanta un acta y procede a la siguiente etapa de forma inmediata.")
        
    elif paso_pae == "3. Embargo":
        st.error("🔒 **Etapa 3: El Embargo (Aseguramiento de Bienes)**")
        st.write("El ejecutor procede a embargar bienes suficientes para cubrir la deuda principal, multas y recargos. **El contribuyente tiene el derecho de señalar los bienes primero** (Art. 155 CFF).")
        st.markdown("""
        **Orden legal estricto para embargar:**
        1. Dinero y Cuentas Bancarias (Lo favorito del SAT hoy en día).
        2. Acciones y bonos.
        3. Bienes muebles (maquinaria, vehículos).
        4. Bienes inmuebles (casas, terrenos).
        """)
        
    elif paso_pae == "4. Avalúo":
        st.error("⚖️ **Etapa 4: El Avalúo de los Bienes**")
        st.write("Una vez embargados (por ejemplo, una maquinaria), el SAT necesita saber cuánto valen para poder venderlos. Se nombran peritos valuadores.")
        st.info("💡 *Defensa:* El contribuyente tiene derecho a presentar a su propio perito valuador si no está de acuerdo con el precio que le fijó el SAT.")
        
    elif paso_pae == "5. Remate":
        st.error("🔨 **Etapa 5: Remate y Adjudicación (Venta)**")
        st.write("Los bienes embargados y valuados se subastan públicamente. Cualquier ciudadano puede comprarlos. El dinero obtenido se usa para pagar la deuda al SAT.")
        st.success("✅ *Fin del PAE:* Si sobra dinero de la venta (remanente), se le devuelve al contribuyente. Si falta, el SAT puede embargar más bienes.")
