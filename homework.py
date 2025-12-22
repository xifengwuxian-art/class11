import cv2
import numpy as np


def apply_offset(channel, offset):
    if offset > 0:
        channel = cv2.add(channel, offset)       
    elif offset < 0:
        channel = cv2.subtract(channel, -offset) 
    return channel

def apply_color_filter(image, filter_type,
                       red_offset, green_offset, blue_offset):
    
    img = image.copy()

    b, g, r = cv2.split(img)

    b = apply_offset(b, blue_offset)
    g = apply_offset(g, green_offset)
    r = apply_offset(r, red_offset)

    img = cv2.merge([b, g, r])

    if filter_type == "red_tint":
        img[:, :, 0] = 0  
        img[:, :, 1] = 0  
    elif filter_type == "green_tint":
        img[:, :, 0] = 0  
        img[:, :, 2] = 0  
    elif filter_type == "blue_tint":
        img[:, :, 1] = 0  
        img[:, :, 2] = 0  

    return img

image_path = r"C:/Users/xifen/Desktop/python/class9/example.jpg"
image = cv2.imread(image_path)

if image is None:
    print("Error, image not found")
else:
    filter_type = "original"

    red_offset = 0
    green_offset = 0
    blue_offset = 0
    step = 10

    print("Press the following keys:")
    print("r - red tint")
    print("g - green tint")
    print("b - blue tint")
    print("i - increase red intensity")
    print("d - decrease blue intensity")
    print("UP   arrow - increase green intensity")
    print("DOWN arrow - decrease red intensity")
    print("s - save current image")
    print("q - quit")

    while True:
        filter_image = apply_color_filter(
            image, filter_type,
            red_offset, green_offset, blue_offset
        )

        cv2.imshow("filter image", filter_image)
        key = cv2.waitKey(30) & 0xFF


        if key == ord('r'):
            filter_type = "red_tint"
            print("mode: red tint")
        elif key == ord('g'):
            filter_type = "green_tint"
            print("mode: green tint")
        elif key == ord('b'):
            filter_type = "blue_tint"
            print("mode: blue tint")
        elif key == ord('i'):
            red_offset += step
            print("increase red, offset =", red_offset)
        elif key == ord('d'):
            blue_offset -= step
            print("decrease blue, offset =", blue_offset)

        elif key == 82:  
            green_offset += step
            print("increase green, offset =", green_offset)
        elif key == 84:  
            red_offset -= step
            print("decrease red, offset =", red_offset)

        elif key == ord('s'):
            
            filename = input("Enter file name to save (e.g. output.png): ")
            if filename.strip() == "":
                filename = "output.png"
            cv2.imwrite(filename, filter_image)
            print("Saved as", filename)

        elif key == ord('q'):
            print("Exiting")
            break

    cv2.destroyAllWindows()
