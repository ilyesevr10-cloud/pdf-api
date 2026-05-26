from flask import Flask, request, send_file
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
import io

app = Flask(__name__)

@app.route('/generate-pdf', methods=['POST'])
def generate_pdf():
    data = request.json
    
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Titre
    elements.append(Paragraph(f"DEVIS N° : {data.get('numero', '')}", styles['Title']))
    elements.append(Paragraph(f"Date : {data.get('date', '')}", styles['Normal']))
    elements.append(Spacer(1, 20))

    # Client
    elements.append(Paragraph("CLIENT", styles['Heading2']))
    elements.append(Paragraph(f"Nom : {data.get('nom', '')}", styles['Normal']))
    elements.append(Paragraph(f"Entreprise : {data.get('entreprise', '')}", styles['Normal']))
    elements.append(Paragraph(f"Adresse : {data.get('adresse', '')}", styles['Normal']))
    elements.append(Spacer(1, 20))

    # Détail commande
    elements.append(Paragraph("DÉTAIL DE LA COMMANDE", styles['Heading2']))
    table_data = [
        ['Produit', 'Quantité', 'Total HT'],
        [data.get('produit', ''), str(data.get('quantite', '')), data.get('total_ht', '')]
    ]
    table = Table(table_data, colWidths=[250, 100, 150])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 20))

    # Totaux
    elements.append(Paragraph(f"Sous-total HT : {data.get('total_ht', '')}", styles['Normal']))
    elements.append(Paragraph(f"TVA 20% : {data.get('tva', '')}", styles['Normal']))
    elements.append(Paragraph(f"Total TTC : {data.get('total_ttc', '')}", styles['Heading2']))
    elements.append(Spacer(1, 20))
    elements.append(Paragraph("Conditions de paiement : 30 jours", styles['Normal']))
    elements.append(Paragraph("Validité du devis : 30 jours", styles['Normal']))

    doc.build(elements)
    buffer.seek(0)
    
    return send_file(buffer, mimetype='application/pdf', as_attachment=True, download_name='devis.pdf')

if __name__ == '__main__':
    app.run(port=5000)