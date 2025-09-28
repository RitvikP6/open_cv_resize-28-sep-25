import cv2

# Load the image
image = cv2.imread('Coding.jpg')

# 1. Check if the image loaded successfully
if image is None:
    print("Error: Could not load image. Check the file path.")
else:
    # 2. Define the desired new dimensions
    width = 400
    height = 600
    dim = (width, height)

    # 3. Resize the image data itself
    resized_image = cv2.resize(image, dim, interpolation=cv2.INTER_AREA)

    # 4. Create the display window
    # cv2.WINDOW_AUTOSIZE is often better when you've resized the image data
    cv2.namedWindow('Resized Image', cv2.WINDOW_AUTOSIZE)

    # 5. Display the *resized* image
    cv2.imshow('Resized Image', resized_image)

    # The resizeWindow call is no longer necessary if using WINDOW_AUTOSIZE

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    # Print the dimensions of the resized image
    print(f"Original Image Dimensions: {image.shape}")
    print(f"Resized Image Dimensions: {resized_image.shape}")