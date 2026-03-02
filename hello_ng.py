from nicegui import ui

with ui.header():
    ui.label('Hello, NiceGUI!').classes('text-6xl')
    
with ui.row(wrap=False, align_items='center'):
    ui.label('This is a simple example of a NiceGUI application.')
    
    with ui.card():
        ui.label('You can create interactive web or desktop based applications with Python!')
        ui.button('Click me', on_click=lambda: ui.notify('Button clicked!'))

ui.run(window_size=(800, 600))