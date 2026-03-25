import flet as ft
def main(page: ft.Page):
    def changeColor(e):
        r = int(redslider.value)
        g = int(greenslider.value)
        b = int(blueslider.value)
 

        page.bgcolor = f"#{r:02x}{g:02x}{b:02x}"
        colorText.value = f"RGB: ({r}, {g}, {b})"
 

    redslider = ft.Slider(label="Reod", value=0, min=0, max=255, divisions=255, on_change=changeColor)
    greenslider = ft.Slider(label="Green", value=0, min=0, max=255, divisions=255, on_change=changeColor)
    blueslider = ft.Slider(label="Blue", value=0, min=0, max=255, divisions=255, on_change=changeColor)
    colorText = ft.Text(value="RGB: (0, 0, 0)")
 
 
    page.add(colorText, redslider, greenslider, blueslider)
 
ft.run(main=main)