from flask import Flask , render_template , request , redirect , url_for , abort
import os
from datetime import datetime
import requests

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY")



#

# CHECK AGENT    
@app.before_request
def allow_only_mobile():
    user_agent = request.user_agent.string.lower()

    mobile_keywords = [
        "android", "iphone", "ipad", "ipod", "mobile"
    ]

    if not any(keyword in user_agent for keyword in mobile_keywords):
        abort(403)  # Blocks desktop users




# FEEDBACK ***************************
os.makedirs("feedbacks", exist_ok=True)
os.makedirs("Search", exist_ok=True)

@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        rating = request.form['rating']
        message = request.form['message']

        # Create a unique filename using the date and time
        
        #Save the Name as date and time 
        filename = datetime.now().strftime("%d-%m-%Y(%H-%M).txt")

        filepath = os.path.join("feedbacks", filename)

        # Save the feedback to a text file
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Email: {email}\n")
            file.write(f"Rating: {rating}\n")
            file.write(f"Message: r i{message}\n")        # Send notification to phone
        try:
            message = f"""New feedback received!
    
    Name: {name}
    email: {email}
    Feedback: {message}
    
    Hotmusic.com has received a new feedback."""
    
            requests.post(
                "https://ntfy.sh/uploaded_feedback",
                data=message.encode("utf-8"),
                headers={
                    "Title": "New Feedback",
                    "Priority": "high",
                    "Tags": "musical_note"
                  
                }
            )
    
            # Show sent
            return render_template("Feedback sent.html")
        except:
            return "<h1>Network Error</h1>"



##****************************





##UPLOAD SONG 

@app.route("/Upload", methods=["GET", "POST"])
def upload_song():

    if request.method == "POST":

        title = request.form.get("title")
        artist = request.form.get("artist")
        album = request.form.get("album")
        description = request.form.get("description")
        release_date = request.form.get("release_date")

        cover = request.files.get("cover")
        song = request.files.get("song")

        # Create folder for this song
        song_folder = os.path.join("Uploaded songs", title)
        os.makedirs(song_folder, exist_ok=True)

        # Save cover image
        cover.save(os.path.join(song_folder, cover.filename))

        # Save MP3
        song.save(os.path.join(song_folder, song.filename))

        # Save information
        with open(
            os.path.join(song_folder, "info.txt"),
            "w",
            encoding="utf-8"
        ) as file:

            file.write(f"Song Title: {title}\n")
            file.write(f"Artist: {artist}\n")
            file.write(f"Album: {album}\n")
            file.write(f"Description: {description}\n")
            file.write(f"Release Date: {release_date}\n")
            file.write(f"Cover: {cover.filename}\n")
            file.write(f"Song: {song.filename}\n")

        # Send notification to phone
        try:
            message = f"""🎵 New Song Uploaded!
    
    Song: {title}
    Artist: {artist}
    Album: {album}
    
    Your music website has received a new song."""
    
            requests.post(
                "https://ntfy.sh/uploaded_songs",
                data=message.encode("utf-8"),
                headers={
                    "Title": "New Song Uploaded",
                    "Priority": "high",
                    "Tags": "musical_note"
                  
                }
            )
    
            # Show success 
            return redirect(url_for("home", uploaded_successfully="true"))  
        except:
            return "Network Error "

    return render_template("Upload.html")
##########








#Home page
@app.route("/", methods=["POST","GET"])
def home():
    if request.method == "POST":
        user  = request.form["nm"]         
     
     
                       
# SEARCH  FOR SIMILAR    
        polog_21 = ["21 ","Polo g 21","21 polo "]    
        if user in polog_21:
            return render_template("21.html")          
               
        yo_maps = ["Yo maps ","yo maps","Yo boy"]    
        if user in yo_maps:
            return render_template("Yo maps.html")          
            
        bho=["Barely holding on ","Barely holdin on","Bho"]  
        if user in bho:
            return render_template("Barely holding on.html")
                       
                       
                       
                       
                       
                       
                       
                       
                       
            
# Save searched in folder 
        if user:
            path = os.path.join("Search", user)
            save_search=open(path,"w")
            save_search.write(user)                         #                                                                                                                                                                                                                           
                                                    
####           
        return redirect(url_for("user", search=user))
    else:     
        return render_template("home.html")
###



#Search
@app.route("/<search>",methods=["POST","GET"])
def user(search):
    search = search.strip()
    try:
        return render_template(f"{search}.html")
    except:
        return redirect(url_for("home", not_found="true"))



        
        

#ARTISTS SEARCHEBLE SEARCH BARS

#Yo maps
@app.route("/Yo maps" ,methods=["POST","GET"])
def ym():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Yo maps.html")
###


#Chile on
@app.route("/Chile one" ,methods=["POST","GET"])
def co():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Chile one.html")
###


#Towela
@app.route("/Towela" ,methods=["POST","GET"])
def twl():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Towela.html")
###


#Bloodkid
@app.route("/Bloodkid" ,methods=["POST","GET"])
def bk():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Bloodkid.html")
###


#Dizo west 
@app.route("/Dizo west" ,methods=["POST","GET"])
def dw():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Dizo west.html")
###



#Polo g
@app.route("/Polo g" ,methods=["POST","GET"])
def polo():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Polo g.html")
###

    
#Juice wrld
@app.route("/Juice wrld" ,methods=["POST","GET"])
def jw():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Juice wrld.html") 
###      
          

#Central cee
@app.route("/Central cee" ,methods=["POST","GET"])
def cc():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Central cee.html")
###      


#NBA
@app.route("/NBA" ,methods=["POST","GET"])
def nba():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("NBA.html")
###      


#Ynw melly ()
@app.route("/Ynw melly" ,methods=["POST","GET"])
def ynw():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Ynw melly.html")
###    




#SONGS SEARCHEBLE SEARCH BARS

#21
@app.route("/21" ,methods=["POST","GET"])
def polog21():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("21.html")
###


#Rapstar
@app.route("/Rapstar" ,methods=["POST","GET"])
def rs():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Rapstar.html")
###

   
#Barely holding on
@app.route("/Barely holding on" ,methods=["POST","GET"])
def bho():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Barely holding on.html")
###


#Chosen 1
@app.route("/Chosen 1" ,methods=["POST","GET"])
def ch1():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Chosen 1.html")
###


#Thorn
@app.route("/Thorns" ,methods=["POST","GET"])
def thorns():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Thorns.html")
###


#Darkside
@app.route("/Darkside" ,methods=["POST","GET"])
def dsd():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Dark side.html")
###


#I know 
@app.route("/I know" ,methods=["POST","GET"])
def i_know():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("I know.html")
###


#Be something 
@app.route("/Be something" ,methods=["POST","GET"])
def bs():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Be something.html")
###


#Flex
@app.route("/Flex" ,methods=["POST","GET"])
def flex():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Flex.html")
###


#Heart of a giant 
@app.route("/Heart of a giant" ,methods=["POST","GET"])
def hoag():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Heart of a giant.html")
###



#Pop out
@app.route("/Pop out" ,methods=["POST","GET"])
def popout():
    if request.method == "POST":
        user  = request.form["nm"]         
        return redirect(url_for("user", search=user))
    else:     
        return render_template("Pop out.html")
###


#Martin & Gina
@app.route("/Martin & gina",
methods=["POST","GET"])
def martin_gina():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Martin & gina.html")
###

#Through Da Storm
@app.route("/Through da storm",
methods=["POST","GET"])
def through_da_storm():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Through da storm.html")
###


#Deep Wounds
@app.route("/Deep wounds",methods=["POST",
"GET"])
def deep_wounds():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Deep wounds.html")
###



#100k
@app.route("/100k",methods=["POST",
"GET"])
def k100():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("100k.html")
###

#2 Grown
@app.route("/2 grown",methods=["POST",
"GET"])
def two_grown():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("2 grown.html")
###


#223s
@app.route("/223s",methods=["POST",
"GET"])
def two23s():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("223s.html")
###

#3 Headed Goat
@app.route("/3 headed goat",methods=["POST",
"GET"])
def three_headed_goat():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("3 headed goat.html")
###

#6 For 6
@app.route("/6 for 6",methods=["POST",
"GET"])
def six_for_six():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("6 for 6.html")
###


#772 Love
@app.route("/772 love",methods=["POST",
"GET"])
def seven72_love():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("772 love.html")
###

#Adam Sandler
@app.route("/Adam sandler",methods=["POST",
"GET"])
def adam_sandler():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Adam sandler.html")
###

#Ahhh Ha
@app.route("/Ahhh ha",methods=["POST",
"GET"])
def ahhh_ha():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Ahhh ha.html")
###





#All girls are the same
@app.route("/All girls are the same",methods=["POST",
"GET"])
def all_girls_are_the_same():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("All girls are the same.html")
###

#All in
@app.route("/All in",methods=["POST",
"GET"])
def all_in():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("All in.html")
###

#All my life
@app.route("/All my life",methods=["POST",
"GET"])
def all_my_life():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("All my life.html")
###

#Already dead
@app.route("/Already dead",methods=["POST",
"GET"])
def already_dead():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Already dead.html")
###

#Alright
@app.route("/Alright",methods=["POST",
"GET"])
def alright():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Alright.html")
###

#Am begging
@app.route("/Am begging",methods=["POST",
"GET"])
def am_begging():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Am begging.html")
###

#Back 2 back freestyle
@app.route("/Back 2 back freestyle",methods=["POST",
"GET"])
def back_2_back_freestyle():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Back 2 back freestyle.html")
###

#Bae bae
@app.route("/Bae bae",methods=["POST",
"GET"])
def bae_bae():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Bae bae.html")
###

#Band4band
@app.route("/Band4band",methods=["POST",
"GET"])
def band4band():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Band4band.html")
###

#Bandit
@app.route("/Bandit",methods=["POST",
"GET"])
def bandit():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Bandit.html")
###

#Bang bang
@app.route("/Bang bang",methods=["POST",
"GET"])
def bang_bang():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Bang bang.html")
###


#Beautiful pain
@app.route("/Beautiful pain",methods=["POST",
"GET"])
def beautiful_pain():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Beautiful pain.html")
###




#Behind the scene
@app.route("/Behind the scene",methods=["POST",
"GET"])
def behind_the_scene():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Behind the scene.html")
###

#Big business
@app.route("/Big business",methods=["POST",
"GET"])
def big_business():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Big business.html")
###

#Big munani
@app.route("/Big munani",methods=["POST",
"GET"])
def big_munani():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Big munani.html")
###

#Black and white
@app.route("/Black and white",methods=["POST",
"GET"])
def black_and_white():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Black and white.html")
###

#Black hearted
@app.route("/Black hearted",methods=["POST",
"GET"])
def black_hearted():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Black hearted.html")
###

#Blood on my jeans
@app.route("/Blood on my jeans",methods=["POST",
"GET"])
def blood_on_my_jeans():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Blood on my jeans.html")
###



#Boring soul
@app.route("/Boring soul",methods=["POST",
"GET"])
def boring_soul():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Boring soul.html")
###

#Bruce wayne
@app.route("/Bruce wayne",methods=["POST",
"GET"])
def bruce_wayne():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Bruce wayne.html")
###

#Budget
@app.route("/Budget",methods=["POST",
"GET"])
def budget():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Budget.html")
###

#Butter pecan
@app.route("/Butter pecan",methods=["POST",
"GET"])
def butter_pecan():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Butter pecan.html")
###

#Butterfly effect
@app.route("/Butterfly effect",methods=["POST",
"GET"])
def butterfly_effect():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Butterfly effect.html")
###

#Calling my phone
@app.route("/Calling my phone",methods=["POST",
"GET"])
def calling_my_phone():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Calling my phone.html")
###

#Casi casi
@app.route("/Casi casi",methods=["POST",
"GET"])
def casi_casi():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Casi casi.html")
###




#Chafina
@app.route("/Chafina",methods=["POST",
"GET"])
def chafina():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Chafina.html")
###

#Champagne papi
@app.route("/Champagne papi",methods=["POST",
"GET"])
def champagne_papi():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Champagne papi.html")
###

#Charleh
@app.route("/Charleh",methods=["POST",
"GET"])
def charleh():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Charleh.html")
###



#Cigarettes
@app.route("/Cigarettes",methods=["POST",
"GET"])
def cigarettes():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Cigarettes.html")
###

#City girls
@app.route("/City girls",methods=["POST",
"GET"])
def city_girls():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("City girls.html")
###

#Close friends
@app.route("/Close friends",methods=["POST",
"GET"])
def close_friends():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Close friends.html")
###

#Cold shoulder
@app.route("/Cold shoulder",methods=["POST",
"GET"])
def cold_shoulder():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Cold shoulder.html")
###

#Come & go
@app.route("/Come & go",methods=["POST",
"GET"])
def come_go():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Come & go.html")
###

#Come and go
@app.route("/Come and go",methods=["POST",
"GET"])
def come_and_go():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Come and go.html")
###

#Commitment issues
@app.route("/Commitment issues",methods=["POST",
"GET"])
def commitment_issues():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Commitment issues.html")
###

#Condom
@app.route("/Condom",methods=["POST",
"GET"])
def condom():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Condom.html")
###

#Confessions
@app.route("/Confessions",methods=["POST",
"GET"])
def confessions():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Confessions.html")
###

#Conversations
@app.route("/Conversations",methods=["POST",
"GET"])
def conversations():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Conversations.html")
###




#CRG
@app.route("/Crg",methods=["POST",
"GET"])
def crg():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Crg.html")
###

#Dancehall ting
@app.route("/Dancehall ting",methods=["POST",
"GET"])
def dancehall_ting():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Dancehall ting.html")
###

#Dangerously in love
@app.route("/Dangerously in love",
methods=["POST","GET"])
def dangerously_in_love():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Dangerously in love.html")
###


#Desire
@app.route("/Desire",methods=["POST",
"GET"])
def desire():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Desire.html")
###

#Die with you
@app.route("/Die with you",methods=["POST",
"GET"])
def die_with_you():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Die with you.html")
###

#Different species
@app.route("/Different species",
methods=["POST","GET"])
def different_species():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Different species.html")
###

#Distraction
@app.route("/Distraction",methods=["POST",
"GET"])
def distraction():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Distraction.html")
###

#Do me
@app.route("/Do me",methods=["POST",
"GET"])
def do_me():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Do me.html")
###

#Doja
@app.route("/Doja",methods=["POST",
"GET"])
def doja():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Doja.html")
###

#Drake
@app.route("/Drake",methods=["POST",
"GET"])
def drake2():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Drake.html")
###

#Drip too hard
@app.route("/Drip too hard",
methods=["POST","GET"])
def drip_too_hard():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Drip too hard.html")
###

#Driving nails
@app.route("/Driving nails",
methods=["POST","GET"])
def driving_nails():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Driving nails.html")
###




#Empty
@app.route("/Empty",methods=["POST",
"GET"])
def empty():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Empty.html")
###

#Empty out your pockets
@app.route("/Empty out your pockets",
methods=["POST","GET"])
def empty_out_your_pockets():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Empty out your pockets.html")
###

#Epidemic
@app.route("/Epidemic",methods=["POST",
"GET"])
def epidemic():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Epidemic.html")
###

#Extra
@app.route("/Extra",methods=["POST",
"GET"])
def extra():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Extra.html")
###

#Fast
@app.route("/Fast",methods=["POST",
"GET"])
def fast():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Fast.html")
###


#Feedback sent
@app.route("/Feedback sent",
methods=["POST","GET"])
def feedback_sent():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Feedback sent.html")
###

#Fighting demons
@app.route("/Fighting demons",
methods=["POST","GET"])
def fighting_demons():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Fighting demons.html")
###

#Finer things
@app.route("/Finer things",
methods=["POST","GET"])
def finer_things():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Finer things.html")
###

#Finest
@app.route("/Finest",methods=["POST",
"GET"])
def finest():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Finest.html")
###

#Flaws and sins
@app.route("/Flaws and sins",
methods=["POST","GET"])
def flaws_and_sins():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Flaws and sins.html")
###


#Flowers
@app.route("/Flowers",methods=["POST",
"GET"])
def flowers():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Flowers.html")
###

#Fn
@app.route("/Fn",methods=["POST",
"GET"])
def fn():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Fn.html")
###

#Forever be mine
@app.route("/Forever be mine",
methods=["POST","GET"])
def forever_be_mine():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Forever be mine.html")
###





#Fortworth
@app.route("/Fortworth",methods=["POST",
"GET"])
def fortworth():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Fortworth.html")
###

#Freddy Krueger
@app.route("/Freddy krueger",methods=["POST",
"GET"])
def freddy_krueger():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Freddy krueger.html")
###

#Free the bros
@app.route("/Free the bros",methods=["POST",
"GET"])
def free_the_bros():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Free the bros.html")
###

#Gang gang
@app.route("/Gang gang",methods=["POST",
"GET"])
def gang_gang():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Gang gang.html")
###

#GBP
@app.route("/Gbp",methods=["POST",
"GET"])
def gbp():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Gbp.html")
###

#Geenie
@app.route("/Geenie",methods=["POST",
"GET"])
def geenie():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Geenie.html")
###

#Genie
@app.route("/Genie",methods=["POST",
"GET"])
def genie():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Genie.html")
###

#Glo limit
@app.route("/Glo limit",methods=["POST",
"GET"])
def glo_limit():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Glo limit.html")
###

#Go stupid
@app.route("/Go stupid",methods=["POST",
"GET"])
def go_stupid():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Go stupid.html")
###

#God and time
@app.route("/God and time",methods=["POST",
"GET"])
def god_and_time():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("God and time.html")
###

#God featuring woman
@app.route("/God featuring woman",methods=["POST",
"GET"])
def god_featuring_woman():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("God featuring woman.html")
###

#Gods eye
@app.route("/Gods eye",methods=["POST",
"GET"])
def gods_eye():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Gods eye.html")
###

#Got damn
@app.route("/Got damn",methods=["POST",
"GET"])
def got_damn():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Got damn.html")
###

#Gunna
@app.route("/Gunna",methods=["POST",
"GET"])
def gunna():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Gunna.html")
###


#Hard body
@app.route("/Hard body",methods=["POST",
"GET"])
def hard_body():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Hard body.html")
###




#Hate the other side
@app.route("/Hate the other side",methods=["POST",
"GET"])
def hate_the_other_side():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Hate the other side.html")
###

#Hear me calling
@app.route("/Hear me calling",methods=["POST",
"GET"])
def hear_me_calling():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Hear me calling.html")
###

#Heart and soul
@app.route("/Heart and soul",methods=["POST",
"GET"])
def heart_and_soul():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Heart and soul.html")
###

#Heart of a giant
@app.route("/Heart of a giant",methods=["POST",
"GET"])
def heart_of_a_giant():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Heart of a giant.html")
###

#Heartbreak nemidanso
@app.route("/Heartbreak nemidanso",methods=["POST",
"GET"])
def heartbreak_nemidanso():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Heartbreak nemidanso.html")
###

#Heatless
@app.route("/Heatless",methods=["POST",
"GET"])
def heatless():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Heatless.html")
###

#Hello
@app.route("/Hello",methods=["POST",
"GET"])
def hello():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Hello.html")
###


#Home ain't home
@app.route("/Home ain't home",methods=["POST",
"GET"])
def home_aint_home():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Home ain't home.html")
###

#House arrest tingz
@app.route("/House arrest tingz",methods=["POST",
"GET"])
def house_arrest_tingz():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("House arrest tingz.html")
###

#Hype life
@app.route("/Hype life",methods=["POST",
"GET"])
def hype_life():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Hype life.html")
###

#I forgive them
@app.route("/I forgive them",methods=["POST",
"GET"])
def i_forgive_them():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("I forgive them.html")
###


#I want it
@app.route("/I want it",methods=["POST",
"GET"])
def i_want_it():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("I want it.html")
###

#If you like
@app.route("/If you like",methods=["POST",
"GET"])
def if_you_like():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("If you like.html")
###




#In my head
@app.route("/In my head",methods=["POST",
"GET"])
def in_my_head():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("In my head.html")
###

#It's over
@app.route("/It's over",methods=["POST",
"GET"])
def its_over():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("It's over.html")
###

#Janice stfu
@app.route("/Janice stfu",methods=["POST",
"GET"])
def janice_stfu():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Janice stfu.html")
###

#Juice wrld
@app.route("/Juice wrld",methods=["POST",
"GET"])
def juice_wrld():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Juice wrld.html")
###

#Kacey talk
@app.route("/Kacey talk",methods=["POST",
"GET"])
def kacey_talk():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Kacey talk.html")
###

#Late night thoughts
@app.route("/Late night thoughts",methods=["POST",
"GET"])
def late_night_thoughts():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Late night thoughts.html")
###

#Laugh now cry later
@app.route("/Laugh now cry later",
methods=["POST","GET"])
def laugh_now_cry_later():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Laugh now cry later.html")
###

#Leaked
@app.route("/Leaked",methods=["POST",
"GET"])
def leaked():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Leaked.html")
###

#Lean wit me
@app.route("/Lean wit me",methods=["POST",
"GET"])
def lean_wit_me():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Lean wit me.html")
###

#Let go
@app.route("/Let go",methods=["POST",
"GET"])
def let_go():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Let go.html")
###

#Life's a mess
@app.route("/Life's a mess",methods=["POST",
"GET"])
def lifes_a_mess():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Life's a mess.html")
###

#Lil tjay
@app.route("/Lil tjay",methods=["POST",
"GET"])
def lil_tjay():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Lil tjay.html")
###

#Lil top
@app.route("/Lil top",methods=["POST",
"GET"])
def lil_top():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Lil top.html")
###

#Loading
@app.route("/Loading",methods=["POST",
"GET"])
def loading():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Loading.html")
###

#Lonely child
@app.route("/Lonely child",methods=["POST",
"GET"])
def lonely_child():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Lonely child.html")
###


#Heartless
@app.route("/Heartless",methods=["POST",
"GET"])
def Heartless():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Heartless.html")
###


#Love or lifestyle
@app.route("/Love or lifestyle",methods=["POST",
"GET"])
def love_or_lifestyle():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Love or lifestyle.html")
###

#Lucid dreams
@app.route("/Lucid dreams",methods=["POST",
"GET"])
def lucid_dreams():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Lucid dreams.html")
###

#Mama cry
@app.route("/Mama cry",methods=["POST",
"GET"])
def mama_cry():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Mama cry.html")
###



#Mind of melvin
@app.route("/Mind of melvin",methods=["POST",
"GET"])
def mind_of_melvin():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Mind of melvin.html")
###

#Miracle
@app.route("/Miracle",methods=["POST",
"GET"])
def miracle():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Miracle.html")
###

#Misfit
@app.route("/Misfit",methods=["POST",
"GET"])
def misfit():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Misfit.html")
###

#Mixed personalities
@app.route("/Mixed personalities",methods=["POST",
"GET"])
def mixed_personalities():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Mixed personalities.html")
###

#Moses
@app.route("/Moses",methods=["POST",
"GET"])
def moses():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Moses.html")
###

#Motw
@app.route("/Motw",methods=["POST",
"GET"])
def motw():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Motw.html")
###

#Mulengeni
@app.route("/Mulengeni",methods=["POST",
"GET"])
def mulengeni():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Mulengeni.html")
###

#Murder on my mind
@app.route("/Murder on my mind",methods=["POST",
"GET"])
def murder_on_my_mind():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Murder on my mind.html")
###

#My darling
@app.route("/My darling",methods=["POST",
"GET"])
def my_darling():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("My darling.html")
###

#My man my man
@app.route("/My man my man",methods=["POST",
"GET"])
def my_man_my_man():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("My man my man.html")
###

#Nakuyewa
@app.route("/Nakuyewa",methods=["POST",
"GET"])
def nakuyewa():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Nakuyewa.html")
###



#Nalichinja
@app.route("/Nalichinja",methods=["POST",
"GET"])
def nalichinja():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Nalichinja.html")
###

#National treasure
@app.route("/National treasure",
methods=["POST","GET"])
def national_treasure():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("National treasure.html")
###



#Nba wagwan
@app.route("/Nba wagwan",
methods=["POST","GET"])
def nba_wagwan():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Nba wagwan.html")
###

#Negative energy
@app.route("/Negative energy",
methods=["POST","GET"])
def negative_energy():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Negative energy.html")
###

#Nevada
@app.route("/Nevada",methods=["POST",
"GET"])
def nevada():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Nevada.html")
###

#No heart
@app.route("/No heart",methods=["POST",
"GET"])
def no_heart():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No heart.html")
###

#No introduction
@app.route("/No introduction",
methods=["POST","GET"])
def no_introduction():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No introduction.html")
###

#No love
@app.route("/No love",methods=["POST",
"GET"])
def no_love():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No love.html")
###

#No return
@app.route("/No return",methods=["POST",
"GET"])
def no_return():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No return.html")
###

#No sleep
@app.route("/No sleep",methods=["POST",
"GET"])
def no_sleep():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No sleep.html")
###

#No smoke
@app.route("/No smoke",methods=["POST",
"GET"])
def no_smoke():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No smoke.html")
###

#No time
@app.route("/No time",methods=["POST",
"GET"])
def no_time():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No time.html")
###

#No time wasted
@app.route("/No time wasted",
methods=["POST","GET"])
def no_time_wasted():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("No time wasted.html")
###

#Nokia
@app.route("/Nokia",methods=["POST",
"GET"])
def nokia():
    if request.method == "POST":
        user = request.form["nm"]
        return redirect(url_for("user",
search=user))
    else:
        return render_template("Nokia.html")
###





























if __name__ == "__main__":
    app.run(debug=True)
