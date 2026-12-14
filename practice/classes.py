

RANK_ORDER = ["Iron1", "Iron2", "Iron3", "Bronze1", "Bronze2", "Bronze3", "Silver1", "Silver2", "Silver3", "Gold1", "Gold2", "Gold3", "Platinum1", "Platinum2", "Platinum3", "Diamond1", "Diamond2", "Diamond3", "Ascendant1", "Ascendant2", "Ascendant3", "Immortal1", "Immortal2", "Immortal3", "Radiant"]

"""
Player class
    ◦ Constructor: name, email, current rank, region, list of languages; store each on self
    ◦ Method: take a new rank and update the current rank
"""

class Player:
    
    def __init__(self, name, email, current_rank, peak_rank, region, list_of_languages):
        self.name = name 
        self.email = email 
        self.current_rank = current_rank
        self.region = region 
        self.peak_rank = peak_rank
        self.list_of_languages = list_of_languages 

    def update_rank(self, current_rank):
        if current_rank is not None:
            if current_rank in RANK_ORDER:
                self.current_rank = current_rank 
                if RANK_ORDER.index(current_rank) > RANK_ORDER.index(self.peak_rank): 
                    self.peak_rank = current_rank
            else:
                print("Warning : Rank doesn't exist") 
"""
Review class
    ◦ Constructor: the player who wrote it, stars (1 to 5), comment
"""

class Review:
    def __init__(self, player_name, stars, comment):
        self.player_name = player_name
        self.stars = stars
        self.comment = comment 

"""
Coach class: constructor
    ◦ Takes name, email, current rank, peak rank, bio, price per session, region, list of languages
    ◦ Photo is optional and defaults to nothing
    ◦ Also starts an empty reviews list, is verified = false, is active = true (not passed in)
    ◦ Also starts availability as "offline" (not passed in)
"""

class Coach:
    def __init__(self, name, email, current_rank, peak_rank, bio, price_per_session, region, list_of_languages, photo = None):
        self.name = name   
        self.email = email 
        self.current_rank= current_rank
        self.peak_rank= peak_rank
        self.bio= bio 
        self.price_per_session = price_per_session
        self.region= region
        self.list_of_languages = list_of_languages
        self.photo = photo 
        self.reviews = []
        self.is_verified = False
        self.is_active = True
        self.availabilty = "offline"


        """Coach class: methods
                ◦ Add a review: append it to the reviews list
                ◦ Set price: if negative, print a warning and change nothing
                ◦ rating property: average of review stars, or nothing if no reviews
                ◦ Update rank: check the rank is in RANK_ORDER (warn if not), set current rank, raise peak rank if the new one is higher
                ◦ Set availability: allow only "available", "away" or "offline"; warn on anything else
        """

    def add_review(self,review):
        if review is not None:
            self.reviews.append(review)

    def set_price(self, price):
        if price < 0:
            print("Warning : price cannot be negative")
        else:
            self.price_per_session = price 

    @property
    def rating(self):
        if not self.reviews:
            print("No reviews")
            return None 
        total_rating = 0
        for review in self.reviews:
            # print(self.reviews.comment)
            total_rating += review.stars 
        return round(total_rating/len(self.reviews), 1)



    def update_rank(self, current_rank):
        if current_rank is  None:
            print("Warning") 
        else:
            if current_rank in RANK_ORDER:
                self.current_rank = current_rank 
                if RANK_ORDER.index(current_rank) > RANK_ORDER.index(self.peak_rank): self.peak_rank = current_rank
            else:
                print("Warning : Rank doesn't exist")

    def set_availability(self, availability):

        if availability in ["available", "away", "offline"]:
            self.availabilty = availability
        else:
            print("Warning")

"""
 Booking class
    ◦ Constructor: player, coach, scheduled time (a string for now), duration in minutes, player's notes
    ◦ Status starts as "pending"; cancel reason starts as nothing
    ◦ Methods: confirm, complete, and cancel (takes a reason, saves it, status becomes "cancelled")
    """

class Booking:
    def __init__(self,player, coach, scheduled_time, duration_in_mins, players_notes):
        self.player = player
        self.coach = coach
        self.scheduled_time = scheduled_time
        self.duration_in_mins = duration_in_mins
        self.players_notes = players_notes
        self.status = "pending" 
        self.cancel_reason = None

    def confirm(self):
        if self.status == "pending":
            self.status = "confirmed"
        else:
            print("Warning") 

    def complete(self):
        if self.status == "confirmed":
            self.status = "completed"
        else:
            print("Warning")
        

    def cancel(self, reason):

        if self.status == "confirmed" or self.status == "pending":
            self.cancel_reason = reason
            self.status = "cancelled"
        else:
            print("Warning")


"""
Test at the bottom of the file
    ◦ Create a player and a coach; add two reviews and print the rating
    ◦ Make a booking, confirm it, print its status
    ◦ Try a negative price and check the warning
"""

# p_ravi = Player("ravi","ravi@gmail.com", "Gold2", "Platinum1", "Mumbai", ["English", "Telugu"])
# c_ram = Coach("ram", "ram@gmail.com", "Ascendant2", "Immortal1", "I'll show you that everything makes sense :) ", 200, "Mumbai",["English", "Telugu"])


# c_ram.add_review(Review("vikas",4,"Good"))
# c_ram.add_review(Review("ravi",5, "Super"))

# c_ram.update_rank("Immortal2")

# print("COACH Ram's rating :",c_ram.rating)

# book1 = Booking(p_ravi, c_ram, "9pm", 45, "Need help in Aim")
# book1.confirm()

# print(book1.status)
# c_ram.set_price(-50)
# c_raj = Coach("ram", "ram@gmail.com", "Ascendant2", "Immortal1", "I'll show you that everything makes sense :) ", 200, "Mumbai",["English", "Telugu"])
# p_ravi.update_rank("Gold7")
# print(c_raj.rating)










