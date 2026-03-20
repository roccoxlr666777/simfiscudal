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
    
    /* TOOLTIPS CSS NATIVOS */
    .tooltip-legal {
        position: relative; display: inline-block; color: #880808;
        border-bottom: 2px dotted #880808; cursor: pointer; font-weight: bold;
    }
    .tooltip-legal .tooltiptext {
        visibility: hidden; width: 300px; background-color: #1a252f; color: #fff;
        text-align: center; border-radius: 8px; padding: 12px; position: absolute;
        z-index: 1; bottom: 130%; left: 50%; margin-left: -150px; opacity: 0;
        transition: opacity 0.3s; font-size: 0.9rem; font-weight: normal;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.3); font-family: 'Open Sans', sans-serif;
    }
    .tooltip-legal .tooltiptext::after {
        content: ""; position: absolute; top: 100%; left: 50%; margin-left: -5px;
        border-width: 5px; border-style: solid; border-color: #1a252f transparent transparent transparent;
    }
    .tooltip-legal:hover .tooltiptext { visibility: visible; opacity: 1; }
    
    /* ESTILOS DE DOCUMENTOS SAT Y PAE */
    .documento-sat { background-color: white; padding: 30px; border: 1px solid #ccc; border-top: 8px solid #880808; box-shadow: 5px 5px 15px rgba(0,0,0,0.1); font-family: 'Courier New', monospace; color: #333; margin-top: 15px; }
    .acuse-sat { border: 2px dashed #27ae60; padding: 20px; text-align: center; background-color: #f0fdf4; margin-top: 20px; }
    .carta-invitacion { border: 2px solid #c0392b; padding: 25px; background-color: #fff; font-family: Arial, sans-serif; margin-top:15px; }
    .oficio-pae { background-color: #fff; padding: 35px; border: 1px solid #7f8c8d; font-family: 'Times New Roman', serif; margin-top: 15px; box-shadow: 3px 3px 10px rgba(0,0,0,0.1); }
    .sello-autoridad { text-align: center; border-top: 1px solid #333; margin-top: 40px; padding-top: 10px; font-weight: bold; width: 50%; margin-left: auto; margin-right: auto; }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. ENCABEZADO Y PESTAÑAS
# ==========================================
st.markdown("""
<div style='background-color: #ffffff; padding: 20px; border-radius: 5px; border-left: 8px solid #1a252f; box-shadow: 0px 4px 6px rgba(0,0,0,0.05); margin-bottom: 20px;'>
    <h1 style='margin: 0;'>⚖️ Clínica de Derecho Fiscal y Tributario</h1>
    <p style='margin: 0; font-size: 1.1rem; color: #555;'>Laboratorio Práctico UDAL: CFF, LISR, Regímenes, Trámites y Defensa.</p>
</div>
""", unsafe_allow_html=True)

tab_teoria, tab_regimenes, tab_practica, tab_auditoria = st.tabs([
    "📖 Ley, Derechos y Obligaciones", 
    "🏢 Regímenes y Deducciones por Giro", 
    "💻 Portal Simulado SAT", 
    "🚨 Expediente PAE y Auditoría"
])

# ==========================================
# TAB 1: DERECHOS Y OBLIGACIONES COMPLETAS
# ==========================================
with tab_teoria:
    st.markdown("### ⚖️ La Balanza Fiscal: Contribuyente vs. Autoridad")
    st.write("Pasa el cursor sobre las palabras subrayadas para leer el fundamento legal.")
    
    col_c, col_a = st.columns(2)
    with col_c:
        st.markdown("<div style='background-color: #fff; padding: 20px; border-top: 5px solid #27ae60; border-radius: 8px; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
        st.markdown("#### 🧑‍💼 El Contribuyente")
        st.markdown("**1. Principales Obligaciones:**")
        st.markdown("""
        * <b>Inscripción:</b> Tramitar <div class="tooltip-legal">RFC y e.firma<span class="tooltiptext">Art. 27 y 17-D CFF. Obligatorio para mayores de 18 años.</span></div>.
        * <b>Contacto:</b> Habilitar el <div class="tooltip-legal">Buzón Tributario<span class="tooltiptext">Art. 17-K CFF. Obligatorio para recibir notificaciones electrónicas.</span></div>.
        * <b>Facturación:</b> Emitir <div class="tooltip-legal">CFDI 4.0<span class="tooltiptext">Art. 29 y 29-A CFF. Deben expedirse por los ingresos percibidos o retenciones.</span></div>.
        * <b>Contabilidad:</b> Llevar <div class="tooltip-legal">Contabilidad Electrónica<span class="tooltiptext">Art. 28 CFF. Se debe conservar por 5 años en el Domicilio Fiscal.</span></div>.
        * <b>Declarar y Pagar:</b> Presentar <div class="tooltip-legal">Pagos Provisionales y Anuales<span class="tooltiptext">Día 17 de cada mes (Provisionales). Abril para Anual de Físicas (Art. 150 LISR).</span></div>.
        * <b>Transparencia:</b> Informar el <div class="tooltip-legal">Beneficiario Controlador<span class="tooltiptext">Art. 32-B Ter CFF. Persona física que realmente controla la sociedad.</span></div>.
        """, unsafe_allow_html=True)
        
        st.markdown("**2. Principales Derechos (LFDC):**")
        st.markdown("""
        * <b>Información:</b> Asistencia gratuita de la autoridad (<div class="tooltip-legal">Art. 2 LFDC<span class="tooltiptext">Derecho a ser informado de sus derechos al inicio de facultades de comprobación.</span></div>).
        * <b>Devoluciones:</b> Recibir saldos a favor (<div class="tooltip-legal">Art. 22 CFF<span class="tooltiptext">La autoridad tiene 40 días hábiles para efectuar la devolución tras la solicitud.</span></div>).
        * <b>Defensa:</b> Ser escuchado antes de un crédito fiscal y presunción de <div class="tooltip-legal">Buena Fe<span class="tooltiptext">Art. 21 LFDC. Corresponde a la autoridad probar la evasión.</span></div>.
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_a:
        st.markdown("<div style='background-color: #fff; padding: 20px; border-top: 5px solid #880808; border-radius: 8px; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
        st.markdown("#### 🏛️ La Autoridad Fiscal (SAT)")
        st.markdown("**1. Obligaciones de la Autoridad:**")
        st.markdown("""
        * <b>Asistencia:</b> Proporcionar ayuda gratuita, publicar resoluciones claras (<div class="tooltip-legal">Art. 33 CFF<span class="tooltiptext">Facilitar el cumplimiento mediante módulos y tutoriales.</span></div>).
        * <b>Resolución:</b> Dictar resolución a las peticiones en <div class="tooltip-legal">Plazo Legal<span class="tooltiptext">Art. 37 CFF (Negativa Ficta). Si en 3 meses no responde, se considera negada.</span></div>.
        * <b>Notificaciones Válidas:</b> Actuar con estricto apego al <div class="tooltip-legal">Procedimiento Legal<span class="tooltiptext">Art. 134 CFF. Notificaciones vía Buzón Tributario, Estrados o Personalmente.</span></div>.
        """, unsafe_allow_html=True)

        st.markdown("**2. Facultades y Prerrogativas:**")
        st.markdown("""
        * <b>Gestión y Cobro:</b> Determinar <div class="tooltip-legal">Créditos Fiscales<span class="tooltiptext">Art. 65 CFF. Exigir el pago de impuestos omitidos, actualizaciones y multas.</span></div>.
        * <b>Comprobación:</b> Ejercer facultades de auditoría (<div class="tooltip-legal">Art. 42 CFF<span class="tooltiptext">Visitas Domiciliarias, Revisiones de Gabinete y Electrónicas.</span></div>).
        * <b>Determinación Presuntiva:</b> Calcular ingresos si no hay contabilidad (<div class="tooltip-legal">Art. 55 CFF<span class="tooltiptext">Cuando el contribuyente se opone a la revisión o altera sus registros.</span></div>).
        * <b>Aseguramiento:</b> Inmovilizar <div class="tooltip-legal">Cuentas Bancarias<span class="tooltiptext">Art. 156-Bis CFF. Embargo precautorio cuando hay riesgo de fuga.</span></div>.
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# TAB 2: REGÍMENES COMPLETOS Y PROFESIONES
# ==========================================
with tab_regimenes:
    st.markdown("### 1. Obligaciones Integrales por Régimen Fiscal")
    regimen = st.selectbox("Selecciona un Régimen Fiscal para analizar su marco completo:", [
        "Sueldos y Salarios (Personas Físicas)", 
        "Régimen Simplificado de Confianza (RESICO - Físicas)", 
        "Actividades Empresariales y Profesionales",
        "Personas Morales (Régimen General Título II)"
    ])
    
    if "Sueldos" in regimen:
        st.info("""
        **Obligaciones Completas:**
        1. Proporcionar datos al empleador (RFC y CURP) para la inscripción y emisión de recibos de nómina.
        2. Solicitar constancia de retenciones (opcional con CFDI 4.0).
        3. Presentar **Declaración Anual** obligatoria si: a) Ganan +$400,000 al año, b) Tuvieron 2 o más patrones simultáneos, c) Fueron indemnizados/liquidados, d) Desean aplicar deducciones personales para saldo a favor.
        """)
    elif "RESICO" in regimen:
        st.info("""
        **Obligaciones Completas:**
        1. Mantener ingresos anuales menores a $3.5 millones de pesos.
        2. Mantener **e.firma y Buzón Tributario** activos permanentemente.
        3. Expedir y solicitar CFDI por todos sus ingresos y gastos.
        4. Presentar pagos provisionales a más tardar el día 17 del mes posterior (Tasa 1% a 2.5% sobre ingresos cobrados, **sin deducciones para ISR**).
        5. Presentar Declaración Anual en el mes de abril.
        6. Aceptar la retención del 1.25% de ISR si facturan a Personas Morales.
        """)
    elif "Empresariales" in regimen:
        st.info("""
        **Obligaciones Completas:**
        1. Llevar contabilidad (y enviarla electrónicamente si los ingresos superan $4M).
        2. Expedir CFDI y conservar comprobantes de deducciones.
        3. Presentar pagos provisionales mensuales (Día 17) de ISR e IVA.
        4. Presentar **DIOT** (Declaración Informativa de Operaciones con Terceros) mes a mes.
        5. Presentar Declaración Anual en abril.
        6. Si tienen trabajadores: Inscribirlos al IMSS, retener ISR de salarios y enterarlo.
        """)
    else:
        st.info("""
        **Obligaciones Completas Personas Morales:**
        1. Inscribirse al RFC a través de fedatario público o presencial.
        2. Llevar contabilidad analítica completa.
        3. Expedir CFDI. Formular Estado de Posición Financiera e inventario (31 dic).
        4. Calcular y presentar pagos provisionales con **Coeficiente de Utilidad** (Día 17).
        5. Presentar Declaración Anual a más tardar el 31 de marzo.
        6. Identificar y conservar información del **Beneficiario Controlador**.
        7. Retener impuestos a terceros (Empleados, arrendadores, honorarios).
        """)

    st.markdown("---")
    st.markdown("### 2. Ejemplos de Deducciones por Profesión")
    st.write("La regla de oro del Art. 25 y 103 de la LISR es que los gastos sean **'estrictamente indispensables'** para la actividad.")
    
    giro = st.selectbox("Selecciona un giro profesional para ver cómo aplica en la práctica:", [
        "Abogados (Régimen de Actividad Profesional o RESICO)",
        "Médicos (Régimen de Actividad Profesional o RESICO)",
        "Escuelas Privadas (Persona Moral Título III No Lucrativa o Título II)"
    ])
    
    col_g1, col_g2 = st.columns(2)
    if "Abogados" in giro:
        with col_g1: st.success("✅ **Deducciones (Actividad Profesional):**\n- Licencias vLex/Tirant.\n- Pago de notarios, peritajes, fianzas.\n- Papelería, luz e internet del despacho.\n- Renta del despacho (Amparada con CFDI).")
        with col_g2: st.warning("📌 **Nota Legal RESICO:** Si el abogado elige **RESICO**, no podrá deducir nada de esto para el pago de su ISR (pagará máx 2.5%), pero **sí necesita pedir las facturas para acreditar el IVA** y no pagarlo íntegro al SAT.")
    elif "Médicos" in giro:
        with col_g1: st.success("✅ **Deducciones (Actividad Profesional):**\n- Instrumental quirúrgico y consumibles (gasas, jeringas).\n- Mantenimiento de aparatología médica.\n- Cuotas a colegios médicos y congresos (viáticos).\n- Nómina de enfermeras y asistentes.")
        with col_g2: st.warning("📌 **Nota Legal IVA:** Los servicios médicos que requieren título están **Exentos de IVA** (Art. 15 Fracc. XIV LIVA). Si el médico está en RESICO, no deduce ISR y como no cobra IVA, sus gastos médicos absorben el IVA como un costo adicional.")
    elif "Escuelas" in giro:
        with col_g1: st.success("✅ **Deducciones (Persona Moral):**\n- Nómina del cuerpo docente.\n- Mantenimiento de instalaciones y laboratorios.\n- Material didáctico, proyectores, software educativo.\n- Publicidad para captación de alumnos.")
        with col_g2: st.warning("📌 **Nota Legal Título III:** Si la escuela tiene *Autorización o RVOE*, puede tributar en el Título III (No lucrativas), lo que significa que **no paga ISR** por las colegiaturas, siempre que reinvierta todo en educación y no reparta dividendos.")

# ==========================================
# TAB 3: PORTAL PRÁCTICO (CUESTIONARIO, BUZÓN Y DESCARGAS)
# ==========================================
with tab_practica:
    st.markdown("### 💻 Simulador de Trámites y Documentos SAT")
    tramite_sel = st.selectbox("Selecciona el módulo a simular:", [
        "1. Inscripción al RFC (Cuestionario de Actividades)",
        "2. Buzón Tributario: Carta Invitación (Discrepancia)",
        "3. Generación de CIF (Descargable)",
        "4. Facturación Electrónica CFDI 4.0 (Descargable)",
        "5. Declaración Mensual con Acuse (Descargable)"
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
                st.error("Por tu nivel de ingresos (>$3.5M), **NO** puedes tributar en RESICO. Quedas inscrito en el **Régimen de Actividades Empresariales y Profesionales**.")
            elif q1 == "Sí" and q2 == "No" and q3 == "No":
                st.success("Quedas inscrito exclusivamente en el **Régimen de Sueldos y Salarios**.")
            elif q2 == "Sí" or q3 == "Sí":
                st.success("¡Felicidades! Cumples los requisitos para inscribirte en el **Régimen Simplificado de Confianza (RESICO)**, gozando de tasas reducidas de ISR (1% a 2.5%).")
            else:
                st.warning("Sin Actividad Económica declarada. Solo inscripción básica.")

    # --- 2. CARTA INVITACIÓN (VIGILANCIA PROFUNDA) ---
    elif "Buzón" in tramite_sel:
        st.markdown("#### Visualizador del Buzón Tributario")
        if st.button("Abrir Notificación Pendiente"):
            st.markdown("""
            <div class='carta-invitacion'>
                <h3 style='color: #c0392b; text-align: center;'>CARTA INVITACIÓN - PROGRAMA DE VIGILANCIA PROFUNDA</h3>
                <p><b>Asunto:</b> Presunta Discrepancia Fiscal (Art. 91 LISR).</p>
                <p>Estimado Contribuyente,</p>
                <p>Esta Autoridad Fiscal, en el ejercicio de sus facultades de gestión y derivado del cruce de información con el Sistema Financiero, ha detectado una presunta omisión en el pago de sus impuestos correspondiente al Ejercicio Fiscal 2025.</p>
                <table style='width:100%; border: 1px solid black; border-collapse: collapse; text-align: center; margin-bottom: 15px;'>
                    <tr style='background-color:#eee;'><th>Ingresos Declarados (CFDI)</th><th>Depósitos Bancarios Detectados</th><th>Diferencia Presunta</th></tr>
                    <tr><td>$120,000.00 MXN</td><td style='color:red;'>$450,000.00 MXN</td><td style='font-weight:bold;'>$330,000.00 MXN</td></tr>
                </table>
                <p>Se le invita a regularizar su situación fiscal presentando sus declaraciones complementarias en un plazo no mayor a <b>10 días hábiles</b>. De hacer caso omiso, el SAT podrá iniciar el ejercicio formal de sus facultades de comprobación.</p>
            </div>
            """, unsafe_allow_html=True)

    # --- 3. CIF DESCARGABLE ---
    elif "CIF" in tramite_sel:
        st.markdown("#### Descarga de Cédula de Identificación Fiscal")
        rfc_cif = st.text_input("Ingresa el RFC:")
        if rfc_cif:
            texto_cif = f"""=================================
CEDULA DE IDENTIFICACION FISCAL (SAT)
=================================
RFC: {rfc_cif.upper()}
ESTATUS EN EL PADRON: ACTIVO - LOCALIZADO
REGIMEN: ACTIVIDAD EMPRESARIAL Y PROFESIONAL
FECHA DE EMISION: {datetime.date.today()}
================================="""
            st.code(texto_cif)
            st.download_button("📥 Descargar Constancia Oficial (TXT)", data=texto_cif, file_name=f"CIF_{rfc_cif}.txt")

    # --- 4. CFDI DESCARGABLE ---
    elif "CFDI" in tramite_sel:
        st.markdown("#### Generador de Facturas 4.0")
        receptor = st.text_input("Nombre / RFC del Receptor:")
        concepto = st.text_input("Concepto o Servicio Facturado:")
        monto = st.number_input("Monto Subtotal ($):", min_value=0.0, value=1500.0)
        
        if st.button("Timbrar Factura al SAT"):
            iva = monto * 0.16
            total = monto + iva
            texto_cfdi = f"""=================================
FACTURA CFDI 4.0 - UUID: 8A5B-9C21-DF34
=================================
RECEPTOR: {receptor.upper()}
CONCEPTO: {concepto.upper()}
USO CFDI: G03 - Gastos en General
=================================
SUBTOTAL: ${monto:,.2f}
IVA (16%): ${iva:,.2f}
TOTAL:    ${total:,.2f}
=================================
SELLO DIGITAL SAT: XyZ123890HJKLLP...
================================="""
            st.code(texto_cfdi)
            st.download_button("📥 Descargar Factura Timbrada (TXT)", data=texto_cfdi, file_name="CFDI_40_UDAL.txt")

    # --- 5. DECLARACIÓN DESCARGABLE ---
    elif "Declaración" in tramite_sel:
        st.markdown("#### Declaración Mensual y Acuse de Recibo")
        ing = st.number_input("Ingresos efectivamente cobrados del mes ($):", value=50000)
        gas = st.number_input("Gastos deducibles autorizados ($):", value=30000)
        impuesto = (ing - gas) * 0.30 if (ing - gas) > 0 else 0
        
        if st.button("Firmar y Presentar Declaración"):
            texto_acuse = f"""=================================
ACUSE DE RECIBO DE DECLARACION - SAT
=================================
TIPO DE DECLARACION: NORMAL MENSUAL
BASE GRAVABLE: ${(ing-gas):,.2f}
ISR A CARGO:   ${impuesto:,.2f}
=================================
LINEA DE CAPTURA: 09876543210987
PAGAR ANTES DE: {datetime.date.today() + datetime.timedelta(days=10)}
================================="""
            st.markdown(f"<div class='acuse-sat'><h3>ISR A CARGO: ${impuesto:,.2f}</h3><p>Declaración procesada. Se ha generado su línea de captura.</p></div>", unsafe_allow_html=True)
            st.download_button("📥 Descargar Acuse de Recibo (TXT)", data=texto_acuse, file_name="Acuse_Declaracion_SAT.txt")

# ==========================================
# TAB 4: AUDITORÍA, EFOS/EDOS Y PAE
# ==========================================
with tab_auditoria:
    st.markdown("### 🚨 Laboratorio de Auditoría y Ejecución Fiscal")
    
    st.markdown("#### 1. Casos Clínicos: Evasión, Elusión y Operaciones Simuladas")
    caso_delito = st.selectbox("Selecciona el esquema fiscal para analizar:", [
        "A. Operaciones Simuladas: EFOS y EDOS (Art. 69-B CFF)",
        "B. Evasión Fiscal (Defraudación - Art. 108 CFF)",
        "C. Elusión Fiscal (Esquemas Reportables - Art. 199 CFF)"
    ])
    
    if "EFOS" in caso_delito:
        st.error("**Esquema de Simulación: Las Factureras (Art. 69-B CFF)**")
        st.markdown("""
        **¿Cómo funciona el esquema?**
        * **EFOS (Empresa Facturadora de Operaciones Simuladas):** Es una empresa "fantasma" o fachada. No tiene activos, ni personal, ni infraestructura, pero está inscrita en el SAT. Su único negocio es **vender facturas (CFDIs)** por servicios que nunca prestó. Cobra una comisión (ej. 5% del valor de la factura).
        * **EDOS (Empresa Deductora de Operaciones Simuladas):** Es una empresa real (ej. una constructora). Compra la factura falsa al EFOS para meterla a su contabilidad.
        
        **Ejemplo Práctico:**
        La *Constructora UDAL* (EDOS) tuvo muchas ganancias este año y no quiere pagar tanto ISR. Contacta a *Consultoría Fantasma S.C.* (EFOS) y le "compra" una factura por $1,000,000 MXN por concepto de "Asesoría de Marketing". La Constructora deduce ese millón (baja su base de impuestos) y acredita el IVA, robándole dinero al fisco.
        
        **Consecuencias (Art. 113 Bis CFF):** Cárcel de 2 a 9 años tanto para el que compra (EDOS) como para el que vende (EFOS) las facturas. El SAT publica a las EFOS en una "Lista Negra" en el DOF.
        """)
        
    elif "Evasión" in caso_delito:
        st.error("**Evasión Fiscal / Defraudación (Art. 108 CFF)**")
        st.markdown("""
        **¿Cómo funciona el esquema?**
        Es el acto **ilegal** de usar engaños o aprovecharse de errores para no pagar (o pagar menos) impuestos. Aquí hay una violación directa y frontal a la ley.
        
        **Ejemplo Práctico:**
        El *Dr. Gómez* tiene un consultorio. Atiende a 10 pacientes al día que le pagan en efectivo. Sin embargo, al final del mes, el Dr. Gómez solo declara al SAT los ingresos de los 2 pacientes que le exigieron factura y le pagaron con tarjeta. Los ingresos en efectivo de los otros 8 pacientes los esconde bajo el colchón o en cuentas de prestanombres.
        
        **Consecuencias:**
        Prisión de 3 meses a 9 años (dependiendo del monto defraudado). Si se usan documentos falsos, el delito se califica y la pena aumenta.
        """)
        
    elif "Elusión" in caso_delito:
        st.warning("**Elusión Fiscal (Esquemas Reportables - Art. 199 CFF)**")
        st.markdown("""
        **¿Cómo funciona el esquema?**
        A diferencia de la evasión, la elusión es **técnicamente legal**. Consiste en usar "vacíos" o "lagunas" en la ley (estrategias fiscales muy agresivas) para reducir la carga tributaria. No se violan leyes, se *estiran*.
        
        **Ejemplo Práctico (Traslado de Intangibles):**
        Una empresa de software en México gana mucho dinero. Para no pagar el 30% de ISR aquí, crea una empresa filial en las Islas Caimán (paraíso fiscal). La empresa en México le transfiere los "Derechos de Marca y Patentes" a la filial en Caimán. Ahora, la empresa mexicana le paga "Regalías" millonarias a su propia filial por usar la marca. Esas regalías son deducibles en México (baja su ISR a casi cero), y el dinero termina en Caimán donde no hay impuestos.
        
        **La Contramedida del SAT:**
        Para combatir esto, el SAT exige a los abogados y contadores que informen obligatoriamente sobre estos **"Esquemas Reportables"** para que el SAT los analice y decida si los rechaza por carecer de "Razón de Negocios" (Art. 5-A CFF).
        """)

    st.markdown("---")
    st.markdown("#### 2. El Procedimiento Administrativo de Ejecución (PAE)")
    st.write("Visualiza los documentos jurídicos y notificaciones que la autoridad emite en cada etapa (Art. 145 al 196 CFF).")
    
    paso_pae = st.select_slider(
        "Avance Procesal del PAE:",
        options=["1. Mandamiento", "2. Requerimiento", "3. Embargo", "4. Avalúo", "5. Remate"]
    )
    
    if paso_pae == "1. Mandamiento":
        st.markdown("""
        <div class='oficio-pae'>
            <div style='text-align:right;'><b>ADMINISTRACIÓN DESCONCENTRADA DE RECAUDACIÓN</b><br>Asunto: Se emite Mandamiento de Ejecución.<br>No. de Crédito: 987654321</div>
            <br><p><b>C. CONTRIBUYENTE</b><br>RFC: XAXX010101000<br>Domicilio: [Domicilio Fiscal Localizado]</p>
            <p>Con fundamento en los artículos 14 y 16 de la CPEUM y 145, 151 y 152 del CFF, se emite el presente <b>MANDAMIENTO DE EJECUCIÓN</b> en virtud de que ha transcurrido el plazo legal de 30 días sin que usted haya cubierto el crédito fiscal firme a su cargo.</p>
            <p>Se ordena al C. Notificador-Ejecutor que se constituya en el domicilio del deudor para que le <b>requiera el pago</b> o proceda al <b>embargo de bienes</b> suficientes para cubrir el interés fiscal.</p>
            <div class='sello-autoridad'>FIRMA ELECTRÓNICA<br>ADMINISTRADOR LOCAL</div>
        </div>
        """, unsafe_allow_html=True)

    elif paso_pae == "2. Requerimiento":
        st.markdown("""
        <div class='oficio-pae'>
            <h3 style='text-align:center;'>ACTA DE REQUERIMIENTO DE PAGO</h3>
            <p>En cumplimiento al Mandamiento de Ejecución, me constituyo en el domicilio fiscal del contribuyente.</p>
            <p>Entiendo la diligencia con el deudor, a quien me identifico y requiero que en este acto demuestre haber realizado el pago del crédito fiscal No. 987654321 por la cantidad de <b>$150,000.00 MXN</b>.</p>
            <p><b>Respuesta:</b> Manifiesta que en este momento NO cuenta con el comprobante de pago ni con los medios para solventar el adeudo.</p>
            <p>Ante la falta de pago, se hace efectivo el apercibimiento y se procede a la etapa de embargo.</p>
        </div>
        """, unsafe_allow_html=True)
        
    elif paso_pae == "3. Embargo":
        st.markdown("""
        <div class='oficio-pae'>
            <h3 style='text-align:center;'>ACTA DE EMBARGO</h3>
            <p>Continuando con la diligencia (Art. 155 CFF), el contribuyente señala los siguientes bienes:</p>
            <ol>
                <li><b>Cuenta Bancaria:</b> Institución BBVA México, a nombre del contribuyente.</li>
                <li><b>Vehículo Automotor:</b> Marca Volkswagen, Modelo 2022, Placas ABC-123.</li>
            </ol>
            <p>El Ejecutor <b>DECLARA FORMALMENTE EMBARGADOS</b> los bienes descritos, ordenándose la inmovilización de los fondos en la cuenta bancaria mediante oficio a la CNBV.</p>
        </div>
        """, unsafe_allow_html=True)

    elif paso_pae == "4. Avalúo":
        st.markdown("""
        <div class='oficio-pae'>
            <div style='text-align:right;'><b>NOTIFICACIÓN DE AVALÚO (Buzón Tributario)</b></div>
            <br><p>Se hace de su conocimiento que el Perito Valuador Oficial ha determinado que el valor base para remate del vehículo embargado es de <b>$280,000.00 MXN</b>.</p>
            <p>Se le otorga un plazo de <b>10 días hábiles</b> para que presente su propio avalúo si existe inconformidad.</p>
        </div>
        """, unsafe_allow_html=True)

    elif paso_pae == "5. Remate":
        st.markdown("""
        <div class='oficio-pae'>
            <h3 style='text-align:center;'>CONVOCATORIA A REMATE PÚBLICO</h3>
            <p>Se convoca al público en general a la subasta (remate en línea) de los bienes embargados, a partir de las 12:00 hrs del próximo lunes:</p>
            <table style='width:100%; border:1px solid #000; text-align:center; border-collapse:collapse;'>
                <tr style='background-color:#eee; border:1px solid #000;'><th>Lote</th><th>Descripción</th><th>Postura Legal (Base)</th></tr>
                <tr style='border:1px solid #000;'><td>1</td><td>Vehículo Volkswagen 2022</td><td>$186,666.66 MXN (2/3 partes del avalúo)</td></tr>
            </table>
        </div>
        """, unsafe_allow_html=True)
