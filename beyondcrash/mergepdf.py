from pypdf import PdfWriter
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

pdf_files = filedialog.askopenfilenames(
        title="Select PDF Files to merge",
        filetypes=[("PDF Files", "*.pdf")]
)

print(pdf_files)

# merger = PdfWriter()
# def pdfmerge(*args)

# pdf_files = ['/mnt/d/01Deepak/03Jobs/Accenture-2026/PaySlipSep26.pdf',
#              '/mnt/d/01Deepak/03Jobs/Accenture-2026/PaySlipOct26.pdf']

# for pdf in pdf_files:
#     merger.append(pdf)

# merger.write("/mnt/d/01Deepak/03Jobs/Accenture-2026/merge26.pdf")
# merger.close()
