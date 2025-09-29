from reportlab.pdfgen import canvas
import pypdf
from pypdf import PdfReader ,PdfWriter
#Making two dummy pdf files

def create_dummypdf(filename,text):
    c = canvas.Canvas(filename)
    c.drawString(100,750,text)
    c.save()
create_dummypdf("pdf1","Hey this is pdf 1")
create_dummypdf("pdf2","Hey this is pdf2")  

#Merging pdf
def merged_pdf(pdflist,mergedpdf_output):
    
    writer = PdfWriter()
    
    
    for file in pdflist:
        content =PdfReader(file)
        for page in content.pages:
            writer.add_page(page)
    print(writer)
        
    with open(mergedpdf_output,'wb') as out:
        writer.write(out)
 
merged_pdf(["pdf1,pdf2",merged_pdf])