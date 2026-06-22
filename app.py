from io import BytesIO
from flask import Flask, render_template, request, send_file
from weasyprint import HTML

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_pdf():
    html_content = request.form.get('html_content', '')
    if not html_content.strip():
        return 'Please provide HTML content to generate a PDF.', 400

    pdf_file = BytesIO()
    HTML(string=html_content, base_url=request.base_url).write_pdf(pdf_file)
    pdf_file.seek(0)

    return send_file(
        pdf_file,
        as_attachment=True,
        download_name='document.pdf',
        mimetype='application/pdf'
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
