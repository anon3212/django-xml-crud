from lxml import etree

def dict_to_xml(data, root_name="response"):
    root = etree.Element(root_name)
    for key, value in data.items():
        child = etree.SubElement(root, key)
        child.text = str(value)
    return etree.tostring(root, pretty_print=True)

def xml_error(message):
    root = etree.Element("error")
    root.text = message
    return etree.tostring(root, pretty_print=True)