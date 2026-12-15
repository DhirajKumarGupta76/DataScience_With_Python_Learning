# Remember the difference:
# - figlet_format() → Directly generates ASCII art.
# - Figlet() → Creates a Figlet object.
# - renderText() → Generates ASCII art using that object.

import pyfiglet

# Convert normal text into ASCII art
dhiraj = pyfiglet.figlet_format("DHIRAJ")

# Print the result
print(dhiraj)

# font styling
f = pyfiglet.Figlet(font='slant')
print(f.renderText('text to render'))

y = pyfiglet.figlet_format(
    'FUCK U ALL',
    font='standard',
    width=80
)

print(y)