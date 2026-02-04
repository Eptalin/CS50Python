from fpdf import FPDF


def main():
    name = input("Name: ")
    shirt = FPDF()
    shirt.add_page()
    shirt.set_font("helvetica", "B", 44)
    shirt.cell(190, 60, "CS50 Shirtificate", new_x="LMARGIN", new_y="TOP", align="C")
    shirt.set_font("helvetica", "", 30)
    shirt.set_text_color(255, 255, 255)
    shirt.image("shirtificate.png", 10, 80, 190, keep_aspect_ratio=True)
    shirt.set_y(135)
    shirt.cell(190, 20, f"{name} took CS50", new_x="LMARGIN", new_y="NEXT", align="C")
    shirt.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
