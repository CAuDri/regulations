"""Generate the landmark signs landmark_0.svg ... landmark_9.svg in ../traffic_signs/landmarks/.

Each sign is templates/landmark_template.svg (frame of the speed limit zone sign, 150 x 150 mm) with a QR code
(error correction level H) that encodes the landmark number. Run:  python scripts/make_landmarks.py
Requires: pip install qrcode lxml
"""
from pathlib import Path

import qrcode
from qrcode.image.svg import SvgPathFillImage
import lxml.etree as ET

HERE = Path(__file__).resolve().parent


def generate_landmark_qr_code_signs(number, template_path, output_path, qr_scale):
    # 1. Load your existing SVG
    parser = ET.XMLParser(remove_blank_text=True, remove_comments=True)
    tree = ET.parse(template_path, parser)
    root = tree.getroot()

    # 2. Get Template Dimensions
    # We need the viewBox to know where the 'center' is
    viewbox = root.get('viewBox').split()
    width = float(viewbox[2])
    height = float(viewbox[3])
    center_x, center_y = width / 2, height / 2

    # 3. Generate the QR Code
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=0,
    )
    qr.add_data(f"{number}")
    qr.make(fit=True)

    qr_img = qr.make_image(image_factory=SvgPathFillImage)
    qr_xml = ET.fromstring(qr_img.to_string())

    # Calculate internal QR size for scaling
    qr_internal_size = float(qr_xml.get('viewBox').split()[2])
    # Scale relative to the sign's width
    scale_factor = (width * qr_scale) / qr_internal_size

    # 4. Create a Group for the QR and Position it
    # We translate to center, then offset by half the scaled size
    offset = (qr_internal_size * scale_factor) / 2
    qr_group = ET.SubElement(root, "g", {
        "id": "generated-qr",
        "transform": f"translate({center_x - offset:.4f}, {center_y - offset:.4f}) scale({scale_factor:.6f})"
    })

    # Move QR paths into our new group. The white background rectangle of the qrcode library has
    # width/height="100%" (= the whole sign, not the QR code), so give it the size of the code.
    for element in qr_xml:
        if ET.QName(element).localname == "rect" and element.get("width") == "100%":
            element.set("width", f"{qr_internal_size:g}")
            element.set("height", f"{qr_internal_size:g}")
        qr_group.append(element)

    # (The numbered box in the middle of the code was removed: the number is only encoded in the QR code.)

    # 5. Save the new Landmark Sign
    tree.write(str(output_path), pretty_print=True, xml_declaration=True, encoding="utf-8")


# Run it
OUT = HERE.parent / "traffic_signs" / "landmarks"
OUT.mkdir(parents=True, exist_ok=True)
for i in range(0, 10):
    generate_landmark_qr_code_signs(i, HERE / "templates" / "landmark_template.svg", OUT / ("landmark_" + str(i) + ".svg"), qr_scale=0.662)
