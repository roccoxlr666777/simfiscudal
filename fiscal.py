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
    .oficio-pae { background-color: #fff; padding: 35px; border: 1px solid #7f8c8d; font-family: 'Times New Roman', serif; margin-top: 15px; box-shadow: 3px 3px 10px rgba(0,0,0,0.1); }
    .sello-autoridad { text-align: center; border-top: 1px solid #333; margin-top: 40px; padding-top: 10px; font-weight: bold; width: 50%; margin-left: auto; margin-right: auto; }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
<div style='background-color: #ffffff; padding: 20px; border-radius: 5px; border-left: 8px solid #1a252f; box-shadow: 0px 4px 6px rgba(0,0,0,0.05); margin-bottom: 20px;'>
    <h1 style='margin: 0;'>⚖️ Clínica de Derecho Fiscal y Tributario</h1>
    <p style='margin: 0; font-size: 1.1rem; color: #555;'>Laboratorio Práctico UDAL: CFF, LISR, Regímenes, Trámites y Defensa.</p>
</div>
""", unsafe_allow_html=True)

tab_teoria, tab_regimenes, tab_practica, tab_auditoria = st.tabs([
    "📖 Derechos y Obligaciones", 
    "🏢 Regímenes y Profesiones", 
    "💻 Portal Simulado SAT", 
    "🚨 Expediente PAE (Actas)"
])

# ==========================================
# TAB 1: DERECHOS Y OBLIGACIONES
# ==========================================
with tab_teoria:
    st.markdown("### ⚖️ La Balanza Fiscal: Contribuyente vs. Autoridad")
    col_c, col_a = st.columns(2)
    with col_c:
        st.markdown("<div style='background-color: #fff; padding: 20px; border-top: 5px solid #27ae60; border-radius: 8px; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
        st.markdown("#### 🧑‍💼 El Contribuyente")
        st.markdown("**Obligaciones Generales:**")
        st.markdown("""
        * <b>Inscripción:</b> Tramitar <div class="tooltip-legal">RFC y e.firma<span class="tooltiptext">Art. 27 y 17-D CFF.</span></div>.
        * <b>Facturación:</b> Emitir <div class="tooltip-legal">CFDI 4.0<span class="tooltiptext">Art. 29 y 29-A CFF.</span></div>.
        * <b>Contabilidad:</b> Llevar <div class="tooltip-legal">Contabilidad Electrónica<span class="tooltiptext">Art. 28 CFF.</span></div>.
        * <b>Declarar y Pagar:</b> Presentar <div class="tooltip-legal">Pagos Provisionales y Anuales<span class="tooltiptext">Día 17 de cada mes.</span></div>.
        """, unsafe_allow_html=True)
        st.markdown("**Derechos (LFDC):**")
        st.markdown("""
        * <b>Información:</b> Asistencia gratuita (<div class="tooltip-legal">Art. 2 LFDC<span class="tooltiptext">Ser informado de sus derechos.</span></div>).
        * <b>Devoluciones:</b> Recibir saldos a favor (<div class="tooltip-legal">Art. 22 CFF<span class="tooltiptext">Plazo de 40 días hábiles.</span></div>).
        * <b>Defensa:</b> Presunción de <div class="tooltip-legal">Buena Fe<span class="tooltiptext">Art. 21 LFDC. La autoridad debe probar evasión.</span></div>.
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_a:
        st.markdown("<div style='background-color: #fff; padding: 20px; border-top: 5px solid #880808; border-radius: 8px; height: 100%; box-shadow: 0 4px 6px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
        st.markdown("#### 🏛️ La Autoridad Fiscal (SAT)")
        st.markdown("**Obligaciones de la Autoridad:**")
        st.markdown("""
        * <b>Asistencia:</b> Publicar resoluciones claras (<div class="tooltip-legal">Art. 33 CFF<span class="tooltiptext">Facilitar cumplimiento.</span></div>).
        * <b>Resolución:</b> Responder peticiones en <div class="tooltip-legal">Plazo Legal<span class="tooltiptext">Art. 37 CFF (Negativa Ficta - 3 meses).</span></div>.
        * <b>Notificaciones:</b> Apego al <div class="tooltip-legal">Procedimiento Legal<span class="tooltiptext">Art. 134 CFF (Buzón, Estrados, Personal).</span></div>.
        """, unsafe_allow_html=True)
        st.markdown("**Facultades de Comprobación:**")
        st.markdown("""
        * <b>Gestión y Cobro:</b> Determinar <div class="tooltip-legal">Créditos Fiscales<span class="tooltiptext">Art. 65 CFF.</span></div>.
        * <b>Comprobación:</b> Ejercer auditorías (<div class="tooltip-legal">Art. 42 CFF<span class="tooltiptext">Visitas, Gabinete, Electrónica.</span></div>).
        * <b>Aseguramiento:</b> Inmovilizar <div class="tooltip-legal">Cuentas Bancarias<span class="tooltiptext">Art. 156-Bis CFF. Embargo precautorio.</span></div>.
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
        1. Proporcionar datos al empleador (RFC y CURP) para la inscripción y emisión de recibos de nómina (CFDI).
        2. Solicitar constancia de retenciones (opcional con CFDI 4.0).
        3. Presentar **Declaración Anual** obligatoria si: a) Ganan +$400,000 al año, b) Tuvieron 2 o más patrones simultáneos, c) Fueron indemnizados/liquidados, d) Desean aplicar deducciones personales para saldo a favor.
        """)
    elif "RESICO" in regimen:
        st.info("""
        **Obligaciones Completas:**
        1. Mantener ingresos anuales menores a $3.5 millones de pesos.
        2. Mantener **e.firma y Buzón Tributario** activos permanentemente (causa de salida).
        3. Expedir y solicitar CFDI por todos sus ingresos y gastos.
        4. Presentar pagos provisionales a más tardar el día 17 del mes posterior (Tasa 1% a 2.5% sobre ingresos cobrados, sin deducciones para ISR).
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
        6. Si tienen trabajadores: Inscribirlos al IMSS, retener ISR de salarios y enterarlo al SAT.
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
    giro = st.selectbox("Selecciona un giro profesional para ver cómo aplica en la práctica:", [
        "Abogados (Régimen de Actividad Profesional o RESICO)",
        "Médicos (Régimen de Actividad Profesional o RESICO)",
        "Escuelas Privadas (Persona Moral Título III No Lucrativa o Título II)"
    ])
    
    col_g1, col_g2 = st.columns(2)
    if "Abogados" in giro:
        with col_g1: st.success("✅ **Deducciones (Actividad Profesional):**\n- Licencias vLex/Tirant.\n- Pago de notarios, peritajes, fianzas.\n- Papelería, luz e internet del despacho.\n- Renta del despacho (Amparada con CFDI con retención si le pagan a persona física).")
        with col_g2: st.warning("📌 **Nota Legal:** Si el abogado elige **RESICO**, no podrá deducir nada de esto para el pago de su ISR (pagará máx 2.5%), pero **sí lo necesita deducir para acreditar el IVA** y no pagarlo íntegro al SAT.")
    elif "Médicos" in giro:
        with col_g1: st.success("✅ **Deducciones (Actividad Profesional):**\n- Instrumental quirúrgico y consumibles (gasas, jeringas).\n- Mantenimiento de aparatología médica.\n- Cuotas a colegios médicos y congresos (viáticos).\n- Nómina de enfermeras y asistentes.")
        with col_g2: st.warning("📌 **Nota Legal:** Los servicios médicos que requieren título están **Exentos de IVA** (Art. 15 Fracc. XIV LIVA). Si el médico está en RESICO, no deduce ISR y como no cobra IVA, sus gastos médicos absorben el IVA como un costo adicional.")
    elif "Escuelas" in giro:
        with col_g1: st.success("✅ **Deducciones (Persona Moral):**\n- Nómina del cuerpo docente.\n- Mantenimiento de instalaciones y laboratorios.\n- Material didáctico, proyectores, software educativo.\n- Publicidad para captación de alumnos.")
        with col_g2: st.warning("📌 **Nota Legal:** Si la escuela tiene *Autorización o RVOE*, puede tributar en el Título III (No lucrativas), lo que significa que **no paga ISR** por las colegiaturas, siempre que reinvierta todo en educación y no reparta dividendos.")

# ==========================================
# TAB 3: PORTAL SAT (TRÁMITES)
# ==========================================
with tab_practica:
    st.markdown("### 💻 Simulador de Trámites y Descargas")
    tramite_sel = st.selectbox("Selecciona la simulación:", [
        "1. Generación de CIF (Descargable)",
        "2. Facturación Electrónica CFDI (Descargable)",
        "3. Declaración Mensual con Acuse (Descargable)"
    ])
    
    if "CIF" in tramite_sel:
        rfc_cif = st.text_input("Ingresa el RFC:")
        if rfc_cif:
            texto_cif = f"RFC: {rfc_cif.upper()}\nESTATUS: ACTIVO - LOCALIZADO\nREGIMEN: ACTIVIDAD EMPRESARIAL"
            st.code(texto_cif)
            st.download_button("📥 Descargar Constancia (TXT)", data=texto_cif, file_name=f"CIF_{rfc_cif}.txt")
    elif "CFDI" in tramite_sel:
        monto = st.number_input("Monto ($):", min_value=0.0, value=1000.0)
        if st.button("Timbrar Factura"):
            iva = monto * 0.16
            texto_cfdi = f"SUBTOTAL: ${monto:,.2f}\nIVA (16%): ${iva:,.2f}\nTOTAL: ${(monto+iva):,.2f}\nSELLO DIGITAL: XyZ123..."
            st.code(texto_cfdi)
            st.download_button("📥 Descargar Factura (TXT)", data=texto_cfdi, file_name="CFDI_40.txt")
    elif "Declaración" in tramite_sel:
        impuesto = 1500.50
        if st.button("Presentar Declaración"):
            texto_acuse = f"ACUSE SAT\nISR A CARGO: ${impuesto:,.2f}\nLINEA DE CAPTURA: 0987654321"
            st.markdown(f"<div class='acuse-sat'><h3>ISR A CARGO: ${impuesto:,.2f}</h3></div>", unsafe_allow_html=True)
            st.download_button("📥 Descargar Acuse (TXT)", data=texto_acuse, file_name="Acuse_SAT.txt")

# ==========================================
# TAB 4: EXPEDIENTE PAE (ACTAS OFICIALES)
# ==========================================
with tab_auditoria:
    st.markdown("### 🚨 Expediente de Ejecución (PAE)")
    st.write("Visualiza los documentos jurídicos y notificaciones que la autoridad emite en cada etapa del Procedimiento Administrativo de Ejecución.")
    
    paso_pae = st.select_slider(
        "Avance Procesal del PAE:",
        options=["1. Mandamiento", "2. Requerimiento", "3. Embargo", "4. Avalúo", "5. Remate"]
    )
    
    if paso_pae == "1. Mandamiento":
        st.markdown("""
        <div class='oficio-pae'>
            <div style='text-align:right;'><b>ADMINISTRACIÓN DESCONCENTRADA DE RECAUDACIÓN DE PUEBLA "1"</b><br>Asunto: Se emite Mandamiento de Ejecución.<br>No. de Crédito: 987654321</div>
            <br><p><b>C. JULIO CESAR GOMEZ QUINTERO</b><br>RFC: GOMJ851231XXX<br>Domicilio: [Domicilio Fiscal]</p>
            <p>Con fundamento en los artículos 14, 16 de la CPEUM y 145, 151 y 152 del Código Fiscal de la Federación, se emite el presente <b>MANDAMIENTO DE EJECUCIÓN</b> en virtud de que ha transcurrido el plazo legal de 30 días sin que usted haya cubierto o garantizado el crédito fiscal firme a su cargo por concepto de ISR e IVA omitidos, multas y recargos, determinado en la resolución No. 12345.</p>
            <p>Por lo anterior, se ordena al C. Notificador-Ejecutor adscrito a esta Administración que se constituya en el domicilio del deudor para que, en el acto de la diligencia, le <b>requiera el pago</b> o en su defecto proceda al <b>embargo de bienes</b> suficientes para cubrir el interés fiscal.</p>
            <div class='sello-autoridad'>FIRMA ELECTRÓNICA<br>ADMINISTRADOR DESCONCENTRADO DE RECAUDACIÓN</div>
        </div>
        """, unsafe_allow_html=True)
        st.caption("📍 El mandamiento justifica la actuación de la autoridad. Si carece de fundamentación o motivación, es ilegal.")

    elif paso_pae == "2. Requerimiento":
        st.markdown("""
        <div class='oficio-pae'>
            <h3 style='text-align:center;'>ACTA DE REQUERIMIENTO DE PAGO</h3>
            <p>En la ciudad de Puebla, siendo las 10:00 horas del día de hoy, el suscrito Notificador-Ejecutor, en cumplimiento al Mandamiento de Ejecución, me constituyo en el domicilio fiscal del contribuyente.</p>
            <p>Cerciorado de ser el domicilio correcto, entiendo la diligencia con el C. Julio César Gómez, a quien me identifico con credencial oficial y le requiero que en este acto demuestre haber realizado el pago del crédito fiscal No. 987654321 por la cantidad de <b>$150,000.00 MXN</b>.</p>
            <p><b>Respuesta del contribuyente:</b> Manifiesta bajo protesta de decir verdad que en este momento NO cuenta con el comprobante de pago ni con los medios líquidos para solventar el adeudo.</p>
            <p>Ante la falta de pago o garantía, se hace efectivo el apercibimiento y se procede de inmediato a la etapa de embargo.</p>
            <div style='display:flex; justify-content:space-around; margin-top:30px;'>
                <div style='border-top:1px solid #000; padding-top:5px; text-align:center;'>Firma del Ejecutor</div>
                <div style='border-top:1px solid #000; padding-top:5px; text-align:center;'>Firma del Contribuyente</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    elif paso_pae == "3. Embargo":
        st.markdown("""
        <div class='oficio-pae'>
            <h3 style='text-align:center;'>ACTA DE EMBARGO</h3>
            <p>Continuando con la diligencia de ejecución (Art. 155 CFF), se le concede al deudor el derecho de señalar bienes para embargo. El contribuyente señala los siguientes bienes, declarando que se encuentran libres de gravamen:</p>
            <ol>
                <li><b>Cuenta Bancaria:</b> Institución BBVA México, Número de Cuenta 0123456789 a nombre del contribuyente.</li>
                <li><b>Vehículo Automotor:</b> Marca Volkswagen, Jetta, Modelo 2022, Placas ABC-123. Se anexa copia de la factura.</li>
            </ol>
            <p>El Ejecutor que suscribe <b>DECLARA FORMALMENTE EMBARGADOS</b> los bienes descritos, quedando el vehículo en depositaría del propio deudor y ordenándose la inmovilización de los fondos en la cuenta bancaria señalada mediante oficio a la CNBV.</p>
            <p>Se designan dos testigos de asistencia para dar fe del acto.</p>
        </div>
        """, unsafe_allow_html=True)
        st.caption("📍 Si el contribuyente se niega a señalar bienes, el Ejecutor tiene el derecho de señalarlos, priorizando dinero y cuentas bancarias.")

    elif paso_pae == "4. Avalúo":
        st.markdown("""
        <div class='oficio-pae'>
            <div style='text-align:right;'><b>NOTIFICACIÓN DE AVALÚO (Vía Buzón Tributario)</b></div>
            <br><p>Por medio del presente, se hace de su conocimiento que en relación a los bienes muebles embargados descritos en el Acta de Embargo, esta autoridad ha designado al Perito Valuador Oficial, quien ha determinado que el valor base para remate del vehículo Volkswagen Jetta 2022 es de <b>$280,000.00 MXN</b>.</p>
            <p>Con fundamento en el Art. 175 del CFF, se le otorga un plazo de <b>10 días</b> para que, en caso de inconformidad, presente su propio avalúo realizado por corredor público o perito valuador con cédula profesional.</p>
        </div>
        """, unsafe_allow_html=True)

    elif paso_pae == "5. Remate":
        st.markdown("""
        <div class='oficio-pae'>
            <h3 style='text-align:center;'>CONVOCATORIA A REMATE PÚBLICO</h3>
            <p>Con fundamento en los artículos 176 y 177 del CFF, se convoca al público en general a la subasta (remate en línea) de los siguientes bienes embargados, la cual tendrá verificativo en la página electrónica de remates del SAT a partir de las 12:00 hrs del próximo lunes:</p>
            <table style='width:100%; border:1px solid #000; text-align:center; border-collapse:collapse;'>
                <tr style='background-color:#eee; border:1px solid #000;'><th>Lote</th><th>Descripción del Bien</th><th>Valor Base (Postura Legal)</th></tr>
                <tr style='border:1px solid #000;'><td>1</td><td>Vehículo Volkswagen Jetta 2022</td><td>$186,666.66 MXN (2/3 partes del avalúo)</td></tr>
            </table>
            <br><p>Los interesados en adquirir los bienes deberán remitir su postura en firme garantizando el 10% del valor base mediante transferencia electrónica. El producto del remate se aplicará a cubrir el crédito fiscal No. 987654321.</p>
        </div>
        """, unsafe_allow_html=True)
