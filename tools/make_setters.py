import glob
import re
from string import Template

setter_regex = re.compile('@(.*?)\.setter')

SETTER_TEMPLATE = Template(
    '    def change_$property(self, newVal):\n'
    '        oldVal = self.$property\n'
    '        self.$property = newVal\n'
    '        return oldVal\n'
)


def insert_setters(source):
    write = False
    with open(source, 'r', encoding='utf=8') as f:
        lines = f.read().split('\n')
    newlines = []
    for line in lines:
        m = setter_regex.search(line)
        if m:
            write = True
            property_name = m.group(1)
            newlines.append(
                SETTER_TEMPLATE.substitute(
                    {'property': property_name}
                )
            )
        newlines.append(line)
    if write:
        with open(source, 'w', encoding='utf=8') as f:
            f.write('\n'.join(newlines))


for source in glob.iglob('../src/nvlib/model/data/*.py'):
    print(source)
    insert_setters(source)
print('Done.')
