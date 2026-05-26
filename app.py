from flask import Flask, request, send_file
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus.flowables import HRFlowable
import io

app = Flask(__name__)

# =========================
# DEVIS PDF
# =========================

@app.route('/generate-pdf', methods=['POST'])
def generate_pdf():

    data = request.json

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    elements = []

    violet = colors.HexColor("#6C3BFF")

    # HEADER
    title = """
    <font size="24"><b>Marcolorie Société</b></font>
    """

    elements.append(Paragraph(title, styles['Title']))

    subtitle = """
    <font size="11" color="#666666">
    Solutions & Automatisations Professionnelles
    </font>
    """

    elements.append(Paragraph(subtitle, styles['Normal']))
    elements.append(Spacer(1, 20))

    line = HRFlowable(
        width="100%",
        thickness=2,
        color=violet
    )

    elements.append(line)
    elements.append(Spacer(1, 20))

    # TITRE
    devis_title = """
    <font size="22" color="#6C3BFF">
    <b>DEVIS</b>
    </font>
    """

    elements.append(Paragraph(devis_title, styles['Title']))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(
        f"<b>Numéro :</b> {data.get('numero', '')}",
        styles['Normal']
    ))

    elements.append(Paragraph(
        f"<b>Date :</b> {data.get('date', '')}",
        styles['Normal']
    ))

    elements.append(Spacer(1, 25))

    # CLIENT
    client_title = """
    <font size="16" color="#6C3BFF">
    <b>CLIENT</b>
    </font>
    """

    elements.append(Paragraph(client_title, styles['Heading2']))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(
        f"<b>Nom :</b> {data.get('nom', '')}",
        styles['Normal']
    ))

    elements.append(Paragraph(
        f"<b>Entreprise :</b> {data.get('entreprise', '')}",
        styles['Normal']
    ))

    elements.append(Paragraph(
        f"<b>Adresse :</b> {data.get('adresse', '')}",
        styles['Normal']
    ))

    elements.append(Spacer(1, 30))

    # TABLEAU
    detail_title = """
    <font size="16" color="#6C3BFF">
    <b>DÉTAIL DE LA COMMANDE</b>
    </font>
    """

    elements.append(Paragraph(detail_title, styles['Heading2']))
    elements.append(Spacer(1, 15))

    table_data = [
        ['Produit', 'Quantité', 'Total HT'],
        [
            data.get('produit', ''),
            str(data.get('quantite', '')),
            data.get('total_ht', '')
        ]
    ]

    table = Table(
        table_data,
        colWidths=[250, 120, 140]
    )

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), violet),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),

        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),

        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),

        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor("#F5F3FF")),

        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor("#DDDDDD")),

        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 11),

        ('BOTTOMPADDING', (0, 1), (-1, -1), 10),
        ('TOPPADDING', (0, 1), (-1, -1), 10),
    ]))

    elements.append(table)

    elements.append(Spacer(1, 30))

    # TOTAUX
    elements.append(Paragraph(
        f"<b>Sous-total HT :</b> {data.get('total_ht', '')}",
        styles['Normal']
    ))

    elements.append(Paragraph(
        f"<b>TVA 20% :</b> {data.get('tva', '')}",
        styles['Normal']
    ))

    elements.append(Spacer(1, 10))

    total = f"""
    <font size="18" color="#6C3BFF">
    <b>Total TTC : {data.get('total_ttc', '')}</b>
    </font>
    """

    elements.append(Paragraph(total, styles['Heading2']))

    elements.append(Spacer(1, 35))

    # FOOTER
    footer = """
    <font size="10" color="#777777">
    Conditions de paiement : 30 jours<br/>
    Validité du devis : 30 jours<br/><br/>

    Merci pour votre confiance.
    </font>
    """

    elements.append(Paragraph(footer, styles['Normal']))

    doc.build(elements)

    buffer.seek(0)

    return send_file(
        buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name='devis.pdf'
    )

# =========================
# PROPOSITION COMMERCIALE IA
# =========================

@app.route('/generate-proposal', methods=['POST'])
def generate_proposal():

    data = request.json

    contenu = data.get("contenu", "")

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "PROPOSITION COMMERCIALE IA",
        styles['Title']
    )

    elements.append(title)

    elements.append(Spacer(1, 20))

    texte = Paragraph(
        contenu,
        styles['BodyText']
    )

    elements.append(texte)

    doc.build(elements)

    buffer.seek(0)

    return send_file(
        buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name='proposal.pdf'
    )

# =========================
# START SERVER
# =========================

if __name__ == '__main__':
    app.run(port=5000)