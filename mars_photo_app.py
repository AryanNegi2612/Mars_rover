from requests import get
from PIL import Image
from io import BytesIO

# Replace with your actual API key
API_KEY = "xDwX4JYcqfgaJIfIcXjR6FOYtU9EZgNAe5En0SGS"


def get_rovers():
    """Fetch the list of available rovers."""
    url = f"https://api.nasa.gov/mars-photos/api/v1/rovers?api_key={API_KEY}"
    response = get(url).json()
    return [rover["name"] for rover in response["rovers"]]


def get_photos(rover, date):
    """Fetch photos for the specified rover and date."""
    url = f"https://api.nasa.gov/mars-photos/api/v1/rovers/{rover}/photos?earth_date={date}&api_key={API_KEY}"
    response = get(url).json()
    return [photo["img_src"] for photo in response["photos"]]


def display_photo(url):
    """Display the photo from the given URL."""
    response = get(url)
    img = Image.open(BytesIO(response.content))
    img.show()


def main():
    print("\nWelcome to the NASA Mars Rover Photo App!\n")

    while True:
        print("\nMain Menu:")
        print("1. Select Rover")
        print("2. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            rovers = get_rovers()
            print("\nAvailable Rovers:")
            for idx, rover in enumerate(rovers, start=1):
                print(f"{idx}. {rover}")

            rover_choice = input("Select a rover by number: ").strip()
            if rover_choice.isdigit() and 1 <= int(rover_choice) <= len(rovers):
                selected_rover = rovers[int(rover_choice) - 1]
                select_date(selected_rover)
            else:
                print("Invalid selection. Returning to main menu.")
        elif choice == "2":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def select_date(rover):
    date = input(f"\nEnter the date (YYYY-MM-DD) for {rover}: ").strip()
    photos = get_photos(rover, date)

    if not photos:
        print(f"No photos found for {rover} on {date}.")
        return

    print("\nPhotos Menu:")
    # Display first 10 photos
    for idx, photo in enumerate(photos[:10], start=1):
        print(f"{idx}. Photo {idx}")

    print("N. Next Page (if available)")
    print("B. Back to Main Menu")

    while True:
        choice = input("Enter your choice: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(photos):
            display_photo(photos[int(choice) - 1])
        elif choice.upper() == "N":
            print("Pagination not implemented yet.")
        elif choice.upper() == "B":
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
