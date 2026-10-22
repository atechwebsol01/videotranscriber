# Full Stack Airbnb Clone with Nextjs 13 App Router

**Length:** 8:40:34 · **Transcribed:** 2026-07-11 17:51

---

**[0:01]** hey there my name is Antonio and Welcome  
**[0:04]** to our exciting tutorial where we'll be  
**[0:06]** building a full stack Airbnb clone with  
**[0:09]** some of the latest and greatest  
**[0:10]** Technologies with next 13 app directory  
**[0:13]** we'll create a highly optimized  
**[0:15]** application that is easy to navigate and  
**[0:18]** lightning fast to load  
**[0:19]** we'll also be leveraging server  
**[0:21]** components to fetch data directly from  
**[0:23]** the database creating a seamless user  
**[0:25]** experience  
**[0:26]** additionally we'll be using client  
**[0:29]** components to build out the UI ensuring  
**[0:31]** a smooth and responsive design  
**[0:34]** with Tailwind CSS we'll be creating a  
**[0:36]** sleek and modern look for our Airbnb  
**[0:38]** clone complete with animations and  
**[0:40]** effects that bring the site to life  
**[0:43]** our design is fully responsive ensuring  
**[0:46]** that it looks great on all devices from  
**[0:48]** desktop to mobile  
**[0:50]** we'll be implementing credential  
**[0:52]** authentication as well as Google and  
**[0:54]** GitHub authentication for a more  
**[0:56]** seamless login process  
**[0:58]** we will also be using cloudinary CDN for  
**[1:01]** image uploads and client phone  
**[1:03]** validation and handling using react hook  
**[1:05]** form  
**[1:07]** to ensure smooth operation we'll be  
**[1:09]** using react toast for server error  
**[1:11]** handling and react date range for  
**[1:13]** calendars we'll also have page loading  
**[1:16]** and empty States and a booking  
**[1:18]** reservation system with guest and owner  
**[1:21]** reservation cancellation  
**[1:23]** our Airbnb clone also features creation  
**[1:26]** and deletion of properties Advanced  
**[1:28]** pricing calculation and an advanced  
**[1:31]** search algorithm that filters results by  
**[1:33]** category date range map location number  
**[1:36]** of guests rooms and bathrooms for  
**[1:39]** example you can filter out properties  
**[1:41]** that have a reservation in your desired  
**[1:43]** date range to travel  
**[1:45]** but we're not stopping there our Airbnb  
**[1:48]** clone also includes a favorite system  
**[1:50]** and shareable URL filters this means  
**[1:53]** that if you select a category location  
**[1:54]** and date range you can share the URL  
**[1:57]** with a logged out friend in another  
**[1:59]** browser and they will see the same  
**[2:01]** results as you  
**[2:02]** so buckle up and get ready to dive into  
**[2:05]** building a full stack Airbnb clone with  
**[2:07]** next 13 app directory server components  
**[2:10]** client components Tailwind design and  
**[2:13]** all the amazing features we've mentioned  
**[2:15]** and in the end I'm going to show you how  
**[2:17]** you can deploy all of that on Virtual  
**[2:22]** so in this part of the tutorial we're  
**[2:24]** going to set up our environment so go  
**[2:26]** into the terminal and write in the  
**[2:28]** following command MPX create next app  
**[2:30]** typescript  
**[2:34]** name your project in my case it's going  
**[2:36]** to be Airbnb bash video  
**[2:38]** or the sland option select yes for the  
**[2:41]** source directory select now and for the  
**[2:43]** experimental app directory you're going  
**[2:45]** to select yes because we are going to be  
**[2:47]** building this Airbnb clone using the  
**[2:49]** newest app router  
**[2:51]** for the import Alias you can just press  
**[2:53]** enter and that is going to default to an  
**[2:55]** add sign and now just wait a moment for  
**[2:57]** all of these packages to install  
**[3:00]** great now let's go ahead and let's open  
**[3:02]** our project  
**[3:04]** so I'm going to select Airbnb video  
**[3:06]** because that's what I named my project  
**[3:10]** and now I want you to go into app folder  
**[3:14]** right here to see the new structure  
**[3:15]** instead of our usual underscore app and  
**[3:18]** underscore document we now have a single  
**[3:20]** file called layout.tsx and instead of  
**[3:23]** the usual index.dsx we now have page.vsx  
**[3:26]** file right here so let's go back into  
**[3:29]** our terminal  
**[3:32]** and let's run the following command to  
**[3:34]** start the project npm run depth  
**[3:41]** and you can go into your browser now to  
**[3:43]** localhost 3000 and just load the new app  
**[3:49]** and we'll greet it with the next 13  
**[3:52]** welcome screen great I'm going to close  
**[3:54]** the terminal for now and I want you to  
**[3:56]** head back into app page that's the SX  
**[3:59]** file right here  
**[4:01]** and let's clean this up so you can  
**[4:03]** select everything in the return function  
**[4:04]** and you can just press delete  
**[4:08]** and instead of that we're going to write  
**[4:10]** a div which is guys just going to say  
**[4:12]** hello Airbnb  
**[4:16]** and just like that you can see that our  
**[4:17]** website updated to say hello Airbnb  
**[4:20]** right here and I'm also going to remove  
**[4:22]** all of the Imports right here  
**[4:25]** like this all right and now I want you  
**[4:29]** to go into app  
**[4:32]** layout.tsx file right here  
**[4:34]** and the first things you will probably  
**[4:36]** notice is this metadata constant so this  
**[4:39]** is a reserved constant in next 13 layout  
**[4:42]** file where you can control your title  
**[4:44]** and description and some other options  
**[4:46]** you can probably see or maybe you can't  
**[4:48]** but my tab name in my browser is create  
**[4:51]** next app and that is controlled from  
**[4:53]** here so if I change it to Airbnb  
**[4:56]** and look again it's going to change to  
**[4:59]** Airbnb and I'm also going to change my  
**[5:01]** description to Airbnb clone great and  
**[5:06]** now I want to show you how easy it is to  
**[5:08]** change the font with next font package  
**[5:11]** so go ahead and Import in curly brackets  
**[5:14]** in anito  
**[5:16]** from next slash font slash Google  
**[5:21]** and now what you're able to do with that  
**[5:23]** is create a constant called font write  
**[5:26]** nunito  
**[5:30]** and open an object inside parenthesis  
**[5:33]** here and just add a subset so subsets is  
**[5:36]** going to be an array which is going to  
**[5:38]** hold Latin like this  
**[5:40]** and what this font does now is exposes  
**[5:43]** the class name which we can give to our  
**[5:45]** body element so go ahead and write class  
**[5:47]** name  
**[5:48]** onto that class name  
**[5:52]** and if you go back into your application  
**[5:54]** once it reloads you see we have a new  
**[5:56]** font great next thing I want to clean up  
**[6:00]** is the app globals.css file so you can  
**[6:04]** go inside you can select everything and  
**[6:06]** you can just press delete and now you  
**[6:08]** will get a plain white page like this  
**[6:10]** and also remove  
**[6:12]** page.module.css as well  
**[6:16]** great now the next thing I want to do is  
**[6:19]** I want to set up Tailwind so go ahead  
**[6:21]** and open your terminal again and you can  
**[6:23]** shut down the application for now  
**[6:25]** and right here I have the Tailwind CSS  
**[6:28]** documentation ready so first things  
**[6:30]** first we have to install some packages  
**[6:32]** so go ahead and run npm install Dash D  
**[6:35]** Tailwind CSS host CSS and Auto prefixer  
**[6:40]** great and now you can go ahead and run  
**[6:43]** the following command npx Tailwind CSS  
**[6:46]** init Dash e  
**[6:51]** and that created two new files let's go  
**[6:53]** ahead and let's take a look at them so  
**[6:55]** we have the new file post CSS config and  
**[6:59]** tailwind.config.js we're going to focus  
**[7:01]** on  
**[7:02]** tailwind.config.js so go ahead and open  
**[7:05]** tailwind.config.js right here and next  
**[7:07]** thing we have to do is we have to add  
**[7:09]** add our template paths so go ahead and  
**[7:12]** write it the following dot slash app  
**[7:15]** slash Asterix Asterix slash Asterix dot  
**[7:18]** curly brackets JS comma PS comma jsx  
**[7:22]** comma TSX and you can just copy that two  
**[7:25]** times for the second one you're gonna  
**[7:27]** write pages and for the last one you're  
**[7:29]** going to write components now  
**[7:31]** technically we don't need anything  
**[7:32]** except app but if you want to play  
**[7:34]** around in the pages folder which you  
**[7:36]** still can and the components folder  
**[7:38]** which you absolutely can uh I want to  
**[7:41]** leave this here just so you don't lose  
**[7:43]** your Styles it's not going to hurt  
**[7:44]** anyone great and last thing we have to  
**[7:47]** do is we have to go into our app again  
**[7:49]** right here in the app folder and select  
**[7:52]** globals.css which we just recently  
**[7:54]** cleaned and inside we have to add our  
**[7:56]** Tailwind direct types so go ahead and  
**[7:58]** run add Tailwind  
**[8:00]** days at Tailwind components and have  
**[8:04]** Tailwind beetles  
**[8:05]** my apologies utilities  
**[8:09]** great you can save this file and now  
**[8:11]** finally you can go into your terminal  
**[8:13]** again  
**[8:16]** and you can run npm run Dev  
**[8:19]** and I'm gonna go back into my localhost  
**[8:21]** 3000.  
**[8:23]** and just click refresh  
**[8:26]** once the page has compiled you're  
**[8:28]** probably not going to see too much of a  
**[8:30]** difference but you will probably notice  
**[8:31]** that the padding around our text has  
**[8:33]** been removed and that is because these  
**[8:36]** direct navs have allowed us to reset our  
**[8:38]** CSS great and now just to test whatever  
**[8:41]** we've done this correctly let's close  
**[8:43]** everything and let's go into app into  
**[8:45]** page.dsx right here and let's add a CSS  
**[8:49]** Tailwind class to this div it's a right  
**[8:51]** class name and just write text Dash  
**[8:55]** rows-500 and tax Dash 2XL for example  
**[8:59]** save the file and as you can see we have  
**[9:01]** enlarged our text and we have added a  
**[9:04]** nice rose color right here great so our  
**[9:08]** Tailwind has been successfully set up  
**[9:10]** last thing I want you to do before we  
**[9:12]** move on is go back into your globals.css  
**[9:14]** file right here and just write the  
**[9:17]** following so I want you to write HTML  
**[9:21]** comma body and root  
**[9:24]** just like this and inside of that you're  
**[9:27]** going to write height 100 you're  
**[9:30]** probably not going to notice any changes  
**[9:31]** but I wrote this just because of all of  
**[9:34]** the elements we are going to need in the  
**[9:36]** future great job you successfully set up  
**[9:38]** the environment  
**[9:40]** so we're going to continue with our  
**[9:42]** tutorial and in this part we're going to  
**[9:44]** add our navigation bar so I'm just gonna  
**[9:46]** unzoom a little bit because I zoomed a  
**[9:49]** lot last time so let's go back and let's  
**[9:52]** go into our app folder and select layout  
**[9:56]** the TSX right here  
**[9:58]** and let's collapse this children inside  
**[10:01]** this body element and above them let's  
**[10:03]** write nav bar like this and if we save  
**[10:06]** we're going to get an error because  
**[10:08]** navbar is not defined so what I want you  
**[10:11]** to do is I want you to go into app  
**[10:13]** folder and create a new folder called  
**[10:16]** components now important thing I want to  
**[10:18]** mention you no longer have to write your  
**[10:20]** components inside the components folder  
**[10:22]** you can write them wherever you want but  
**[10:25]** for the ease of understanding and I  
**[10:27]** think this structure is familiar with  
**[10:29]** everyone I'm gonna keep writing them in  
**[10:31]** the components folder inside the app but  
**[10:33]** you can name this folder whatever you  
**[10:35]** want but in my case it's going to be  
**[10:37]** components and inside these components  
**[10:39]** I'm going to create a new folder called  
**[10:41]** navbar so I can separate my components  
**[10:44]** in a better way and in this number  
**[10:46]** component I'm going to create a new file  
**[10:47]** called navbar.tsx  
**[10:51]** I'm going to name the component navbar  
**[10:54]** and for now all it's going to do is  
**[10:56]** return a div which is going to say I am  
**[10:59]** a navbar like this  
**[11:01]** and now we can go back into our  
**[11:03]** layout.tsx file and we can import the  
**[11:07]** navbar like this great and if you save  
**[11:10]** you should lose the error all right now  
**[11:13]** let's go back into our navbar component  
**[11:15]** and let's add some Styles so the first  
**[11:18]** div is going to have a class name of  
**[11:20]** text W full VG plus white  
**[11:24]** z-10 and Shadow SM like this  
**[11:29]** and you can see that we have our little  
**[11:31]** number right here with a small Shadow  
**[11:33]** and our body has currently disappeared  
**[11:35]** that is because we have put a fixed  
**[11:37]** position on this now bar but we're going  
**[11:39]** to fix that later with some padding good  
**[11:41]** now inside create another div which is  
**[11:44]** going to have the following Styles so  
**[11:46]** class name again  
**[11:48]** and we're going to write py4 and Border  
**[11:51]** Dash B Dash square brackets 1 pixel and  
**[11:55]** that is going to  
**[11:57]** enforce how you see this number you can  
**[11:59]** see how we can clearly distinct between  
**[12:01]** the body and the nav bar here at the top  
**[12:04]** great and now inside of that div we're  
**[12:07]** going to create another component so  
**[12:10]** right now all I want to do is write  
**[12:11]** container like this  
**[12:14]** and for now you can just save and you'll  
**[12:17]** get an error because container does not  
**[12:19]** exist so let's go ahead and let's go  
**[12:22]** into our components so not in the navbar  
**[12:24]** but into components and create a new  
**[12:26]** file called  
**[12:28]** container.dsx so your structure should  
**[12:30]** should look something like this so you  
**[12:32]** have the app folder you have the  
**[12:34]** components folder and inside of  
**[12:36]** components you have the navbar folder  
**[12:37]** where our navbar.tsx is but outside  
**[12:40]** navbar but still inside components you  
**[12:43]** have the container.ds X because  
**[12:45]** container is going to be reused across  
**[12:47]** the app but all of these components we  
**[12:49]** write in navbar are only going to be for  
**[12:51]** navbar great so let's go into  
**[12:54]** container.dsx and let's do the same  
**[12:56]** thing let's name it container right here  
**[12:58]** and let's just write div container like  
**[13:01]** this and now let's go back into our  
**[13:04]** navbar.tsx and let's just import this  
**[13:07]** like that and now if you save the error  
**[13:10]** is gone and you can see the container  
**[13:12]** element right here so I'm gonna head  
**[13:14]** back into the container right here and  
**[13:16]** let's write an interface here  
**[13:18]** interface container props is going to be  
**[13:22]** children which is a type of react.react  
**[13:26]** node  
**[13:27]** and now we can assign these props to  
**[13:29]** this element so react functional  
**[13:31]** component container  
**[13:33]** props and you can just extract the  
**[13:36]** children from the props like this and  
**[13:38]** then you can replace the container with  
**[13:40]** children like this and now we have uh we  
**[13:44]** no longer see our text but if we go back  
**[13:46]** into navbar.dsx and write anything here  
**[13:49]** we can literally write anything like  
**[13:51]** this and save you can see that it is  
**[13:54]** passed as our children to The Container  
**[13:57]** right here great and one thing I want to  
**[13:59]** do before we move on is I want to mark  
**[14:01]** this component as a client component  
**[14:04]** this is something we have to do when we  
**[14:05]** work with the app folder because every  
**[14:08]** component and Page we create inside the  
**[14:10]** app folder is a server component by  
**[14:12]** default and there can be hydration  
**[14:14]** problems if you mix and match Imports  
**[14:17]** with client and server components but  
**[14:19]** don't worry I'm going to show you how to  
**[14:20]** do this in a proper way and of course we  
**[14:22]** are going to use server components to  
**[14:23]** fetch our data directly from the  
**[14:25]** database but the container for now is  
**[14:27]** going to be a styling component so let's  
**[14:30]** just write use client at the top because  
**[14:32]** we are going to import this container in  
**[14:35]** other client components so it's  
**[14:36]** important that this is also a client  
**[14:38]** component great and now let's just  
**[14:41]** collapse this children here because we  
**[14:43]** are going to write some class names in  
**[14:45]** this div so let's write class name  
**[14:48]** and let's write Max W square brackets  
**[14:53]** 2520 pixels below that MX Auto and then  
**[14:58]** we are going to write some viewport  
**[15:00]** options so on extra large screens the PX  
**[15:03]** padding is going to be 20 on MD PX is  
**[15:07]** going to be 10 on small PX is going to  
**[15:10]** be 2 and on extra small PX is going to  
**[15:12]** be 4.  
**[15:14]** there and you can see how now we have  
**[15:16]** this a bit of spacing that we have  
**[15:18]** created great and now we can go back  
**[15:21]** into our navbar component right here and  
**[15:24]** let's write some other elements here so  
**[15:26]** let's start by writing another div  
**[15:28]** inside and let's give it the following  
**[15:31]** class names  
**[15:33]** blacks black slash row item slash Center  
**[15:36]** justify Dash between Gap Dash 3 and MD  
**[15:42]** gap-0 just like that okay and now inside  
**[15:46]** I'm gonna add a logo component so inside  
**[15:48]** this newly created tip just write logo  
**[15:51]** like this with the capital L and if you  
**[15:53]** save of course we get an error and now  
**[15:55]** let's create a new component inside  
**[15:57]** components inside navbar folder so  
**[16:00]** create a new file called  
**[16:03]** logo.bsx just like that  
**[16:06]** great and you can already guess that  
**[16:08]** this component is also going to be  
**[16:09]** needed also going to be needed to be a  
**[16:12]** client component so at the top we're  
**[16:13]** going to write use client like this and  
**[16:16]** the next thing we're going to do is  
**[16:17]** we're going to import image from next  
**[16:19]** image so import image from next slash  
**[16:23]** image  
**[16:24]** and we are also going to import our  
**[16:26]** router but be careful how I'm going to  
**[16:28]** do this so import  
**[16:30]** use router and you might be thinking  
**[16:32]** well I already know this it's from next  
**[16:34]** slash router but in the next 13 we're  
**[16:37]** using the new package so write import  
**[16:40]** use router from next slash navigation  
**[16:44]** and now let's write our components so  
**[16:46]** constant logo  
**[16:49]** it's going to use the router so just  
**[16:51]** write used router like this  
**[16:53]** and it's going to return an image  
**[16:56]** element  
**[16:58]** now let's add some attributes to this  
**[16:59]** image element the alt is going to be  
**[17:02]** logo the class name is going to be  
**[17:05]** hidden on small or mobile devices on MD  
**[17:09]** is going to turn into a block device and  
**[17:11]** cursor is going to be pointer great now  
**[17:14]** let's add the height which is 100 and  
**[17:17]** the width which is also 100 and last  
**[17:20]** thing we have left is the source source  
**[17:22]** is going to be slash Images slash  
**[17:24]** logo.png and if you save and go back  
**[17:27]** into  
**[17:28]** navbar.tsx and import this logo  
**[17:31]** component here  
**[17:33]** let's import logo from  
**[17:36]** logo like this  
**[17:38]** and of course make sure you export  
**[17:40]** default this logo component so go back  
**[17:42]** into logo TSX and Export vehicle logo  
**[17:45]** like this  
**[17:47]** save the file and save navbar make sure  
**[17:50]** you import logo from logo and put the  
**[17:52]** logo here you can see we have a broken  
**[17:54]** image here and that is because we have  
**[17:56]** not added an image in our public file so  
**[17:59]** you can either find the Airbnb logo on  
**[18:01]** Google or you can go into the link in  
**[18:03]** the description and go into my GitHub  
**[18:06]** repository here and go into public  
**[18:08]** folder and go into images  
**[18:11]** and click on logo.png and let's just  
**[18:15]** download this file so I'm gonna right  
**[18:17]** click and save as  
**[18:21]** and in this public folder right here I'm  
**[18:23]** going to create a new folder called  
**[18:24]** images  
**[18:25]** and I'm going to drag and drop the newly  
**[18:28]** downloaded logo inside and make sure  
**[18:30]** it's named logo.png like that and if you  
**[18:34]** go back into Airbnb and click refresh  
**[18:36]** you can see that we have our nice little  
**[18:38]** logo in the left corner great let's  
**[18:42]** close everything so we can learn to  
**[18:44]** navigate through this again so go to app  
**[18:46]** components navbar and navbar again and  
**[18:49]** let's continue working on this so the  
**[18:51]** next thing that this Airbnb nav bar is  
**[18:54]** going to have is the search filters so  
**[18:56]** go ahead and write search like this  
**[18:58]** again if we save we're going to get an  
**[19:00]** error let's go into nav bar and create a  
**[19:02]** new file  
**[19:03]** search.tsx inside  
**[19:06]** and let's just name it search  
**[19:09]** and as always let's just return a div  
**[19:12]** let's go back into navbar and let's  
**[19:14]** import search from search and save and  
**[19:16]** that should fix the error great  
**[19:19]** now let's go into our search.dsx and  
**[19:21]** before we move on I want to install a  
**[19:23]** package here which we are going to need  
**[19:25]** so shut down the app for now and write  
**[19:27]** npm install react Dash icons  
**[19:32]** great after it's installed you can run  
**[19:34]** npm run Dev again and I'm just going to  
**[19:36]** close this terminal and now let's style  
**[19:39]** this a little bit so let's write the  
**[19:42]** following classes here last name  
**[19:48]** order Dash square brackets one pixel  
**[19:52]** W Dash cool MDW Auto  
**[19:57]** py-2 rounded Dash full  
**[20:01]** Shadow SM hover Shadow MD transition  
**[20:07]** and cursor  
**[20:10]** Dash pointer  
**[20:13]** right now we probably won't see anything  
**[20:14]** because we have not added any elements  
**[20:16]** inside this div to actually expand it  
**[20:18]** but before we move on we have to Define  
**[20:21]** this search element as a client  
**[20:23]** component so go to the top and right use  
**[20:25]** the client  
**[20:26]** great now let's go back into styling our  
**[20:30]** search  
**[20:31]** so inside this div create another dip  
**[20:34]** with the following class names  
**[20:36]** last name  
**[20:38]** is going to be Plex Black slash row  
**[20:41]** items Dash Center and justify Dash  
**[20:44]** between  
**[20:45]** and inside of that create another div  
**[20:49]** we're just going to have the following  
**[20:52]** class names  
**[20:54]** text SM font semi bold and px-6  
**[21:00]** and inside of that you can just write  
**[21:02]** anywhere  
**[21:05]** and make sure you refresh your page  
**[21:07]** after you remember we install the  
**[21:10]** package react icons and then we run npm  
**[21:12]** run Dev so just refresh your page to  
**[21:14]** make sure you can see the newest code  
**[21:16]** here all right  
**[21:18]** and now we can see this anywhere box  
**[21:20]** right here great now let's add some more  
**[21:23]** items here so just uh below this  
**[21:25]** anywhere box create another div and give  
**[21:28]** it the following class names  
**[21:33]** hidden SM block  
**[21:36]** text Dash SM font semi bold px-6 border  
**[21:42]** Dash x square brackets 1 pixel Flex dash  
**[21:46]** one and fax Dash Center  
**[21:50]** and inside of that you can just write  
**[21:52]** any week like this and you can see we  
**[21:56]** now have two elements anywhere and any  
**[21:58]** week we have one more element to write  
**[22:00]** so go ahead and just below this and a  
**[22:02]** weak box create another box  
**[22:05]** and let's give you the following classes  
**[22:11]** text Dash SM el-6  
**[22:16]** br-2  
**[22:17]** text Dash gray Dash 600  
**[22:22]** Plex Black slash row item slash Center  
**[22:25]** and GAP Dash three great and inside of  
**[22:30]** that we're going to create two more divs  
**[22:32]** so create another div and give it a  
**[22:34]** class name of hidden Ascent block like  
**[22:38]** this and just write uh add guests like  
**[22:42]** this and you can see now we have ADD  
**[22:44]** guests as the third element but it's a  
**[22:47]** little close to the end right here and I  
**[22:48]** did that on purpose because we're going  
**[22:50]** to add an icon here so create another  
**[22:52]** div inside but just below this add  
**[22:55]** guests div and style it as the following  
**[22:58]** class name  
**[23:02]** 3-2 BG Dash rows Dash 500 rounded Dash  
**[23:07]** full  
**[23:08]** and text White  
**[23:10]** and what we're going to add inside is an  
**[23:13]** icon so go ahead and write bi search  
**[23:15]** with the size of 18 and it is a  
**[23:18]** self-closing element and now we have to  
**[23:19]** import this so go to the top right here  
**[23:22]** and write import to open square brackets  
**[23:24]** sorry curly brackets from  
**[23:27]** react Dash icons slash bi like this  
**[23:31]** and if you save you can see that we have  
**[23:33]** a nice little element here with our  
**[23:35]** filters so we have anywhere any week and  
**[23:37]** add yes once we click on that it's  
**[23:39]** actually going to open a model but we're  
**[23:41]** going to do that later and also  
**[23:43]** depending on the filters we select it's  
**[23:45]** going to change these labels so if we  
**[23:47]** select for example Croatia is going to  
**[23:50]** change anywhere to Croatia and if we  
**[23:52]** select a duration of five days it's  
**[23:53]** going to write five days and same with  
**[23:55]** the number of guests great now let's go  
**[23:58]** back into our navbar component and let's  
**[24:01]** add the last element which is user menu  
**[24:03]** so go ahead and write user menu like  
**[24:06]** this again we're gonna get an error but  
**[24:08]** don't worry just go into navbar and  
**[24:10]** create a new file user menu That's DSX  
**[24:13]** first things first let's name it use  
**[24:15]** client again  
**[24:17]** and let's just write user menu as the  
**[24:20]** name of the component and it's going to  
**[24:21]** return a div go back into navbar and  
**[24:24]** just import this at the top right here  
**[24:26]** as same as we did with container logo  
**[24:29]** search right and now you can see that  
**[24:32]** our element has been centered but we're  
**[24:34]** going to write some more things in this  
**[24:35]** user menu now all right so go ahead and  
**[24:39]** write the following class name for the  
**[24:41]** first div which is relative  
**[24:43]** now inside of that create another div  
**[24:46]** we're going to have the following class  
**[24:47]** names Lex Flex Dash row item just Center  
**[24:51]** and GAP Dash three  
**[24:54]** and inside of that let's just indent  
**[24:56]** this div because it's an inner div  
**[25:00]** this div is actually going to have an on  
**[25:01]** click function but for now we're just  
**[25:03]** going to write on click  
**[25:05]** to an empty function and we're going to  
**[25:07]** replace that later when we add some  
**[25:08]** models which can open but what we can do  
**[25:11]** is give it some Styles so let's go ahead  
**[25:15]** and let's write hidden and the block  
**[25:19]** tax Dash xn font semi bold  
**[25:24]** py-3px-4 rounded Dash 4 however PG Dash  
**[25:29]** neutral Dash 100  
**[25:31]** transition and cursor  
**[25:34]** Dash pointer great and just write the  
**[25:37]** text Airbnb your home  
**[25:40]** that is going to be our button uh when  
**[25:43]** when which when we click is going to  
**[25:45]** open the rent model of course there is  
**[25:47]** no functionality for that now but we are  
**[25:48]** going to add it when we add some models  
**[25:51]** and next to that we're going to have a  
**[25:54]** user menu so just below this ad Airbnb  
**[25:57]** or home div create another div  
**[26:01]** and it's also going to have an on click  
**[26:02]** function  
**[26:04]** which for now  
**[26:06]** it's just going to be an empty function  
**[26:08]** as well  
**[26:09]** and let's give it some classmates so  
**[26:11]** class name  
**[26:13]** b-4 MD py-1 and the the X-2 border Dash  
**[26:21]** square brackets 1 pixel border Dash  
**[26:25]** neutral 200  
**[26:29]** Plex Flex Dash row items Dash Center  
**[26:35]** three rounded Dash full  
**[26:38]** cursor  
**[26:40]** Dash pointer  
**[26:42]** hover Shadow MD and transition  
**[26:47]** great and you can probably see but we  
**[26:49]** have a very small button right here and  
**[26:52]** now we're going to add some elements  
**[26:53]** inside which are going to make it look  
**[26:54]** better so first I'm going to add our  
**[26:56]** menu icon so for that we're going to  
**[26:58]** write AI outline  
**[27:00]** menu  
**[27:02]** and we can import that from react icons  
**[27:05]** so let's go to the top right here  
**[27:07]** and let's write import  
**[27:09]** a outline menu from react Dash icon  
**[27:12]** slash AI  
**[27:15]** great and if I save you can see that we  
**[27:18]** have a little hamburger right here great  
**[27:20]** and just below that we're gonna write  
**[27:22]** another div which is gonna have a very  
**[27:25]** simple class class name  
**[27:28]** hidden and the block like this  
**[27:31]** and inside of that we're actually going  
**[27:33]** to create another element  
**[27:35]** called Avatar if we save of course we  
**[27:38]** get an error so let's go into the uh not  
**[27:41]** into nav bar but just in the components  
**[27:43]** because we are going to reuse Avatar uh  
**[27:45]** one more time in our project and let's  
**[27:47]** create a component in the components  
**[27:50]** folder avatar.psx  
**[27:52]** of course that is also going to be a  
**[27:55]** client function  
**[27:57]** let's name it Avatar like this  
**[28:00]** and what it's going to return uh is  
**[28:03]** actually an image so we're gonna write  
**[28:05]** image which you can import from next  
**[28:07]** slash image it's a self-closing tag and  
**[28:10]** we're going to give it a class name  
**[28:13]** of rounded Dash ooh  
**[28:16]** I  
**[28:17]** of 30 a bit of 30 as well out of Avatar  
**[28:22]** and source which is going to be for now  
**[28:26]** just slash Images slash placeholder that  
**[28:29]** jpeg  
**[28:31]** and now let's go back into user menu and  
**[28:33]** let's import this Avatar right here at  
**[28:36]** the top so import editor from dot dot  
**[28:39]** slash Avatar why can we do this well  
**[28:41]** because user menu is in the navbar  
**[28:43]** folder and Avatar is outside great  
**[28:47]** and now we have a broken image right  
**[28:48]** here and that is because we have not  
**[28:50]** added the placeholder in our images so  
**[28:53]** go back into my repository in the link  
**[28:56]** is in the description and go back into  
**[28:58]** images where you downloaded the logo and  
**[29:00]** now go into  
**[29:01]** placeholder.jpg and just save the file  
**[29:04]** again  
**[29:05]** drag and drop it into your images folder  
**[29:08]** and make sure it's named  
**[29:10]** placeholder.jpg great now you can head  
**[29:13]** into Avatar and you actually don't have  
**[29:15]** to do anything you can just refresh your  
**[29:16]** page and as you can see we now have a  
**[29:19]** nice little menu right here and you can  
**[29:22]** try and collapse this  
**[29:24]** and as you can see it is completely  
**[29:26]** responsive on all devices beautiful all  
**[29:29]** right and now I want to add a little  
**[29:31]** menu that is going to show here once we  
**[29:33]** click on this so let's head back into  
**[29:35]** our user menu right here and let's go to  
**[29:38]** the top and let's write some states so  
**[29:41]** const is open set is open  
**[29:45]** is equal to use state from react and  
**[29:48]** default value is going to be false so  
**[29:50]** you can import your state from react  
**[29:52]** right here great  
**[29:54]** and I want to write another function  
**[29:55]** const toggle open  
**[29:58]** which is a use callback function which  
**[30:00]** you can also import from react  
**[30:03]** and all it's going to do is it's going  
**[30:05]** to reverse the current value of is open  
**[30:07]** so set is open take the current value  
**[30:10]** and just return the opposite of that  
**[30:12]** value using the exclamation point like  
**[30:14]** that great and we can add this to our  
**[30:18]** second on click right after this Airbnb  
**[30:20]** home we can add toggle open like that  
**[30:24]** perfect  
**[30:26]** and now I want you to go all the way  
**[30:28]** here to the bottom  
**[30:30]** and write a conditional it's open using  
**[30:33]** the new state that we just created and  
**[30:36]** if it's open we're going to render  
**[30:37]** another div right here  
**[30:39]** with the following class names  
**[30:42]** the class names are going to be absolute  
**[30:45]** rounded XL  
**[30:47]** Shadow MD  
**[30:49]** W square brackets  
**[30:52]** 40  
**[30:53]** VW MD  
**[30:56]** W Dash three quarters  
**[30:59]** BG is going to be white overflow it's  
**[31:02]** going to be hidden  
**[31:04]** right position is going to be zero and  
**[31:06]** top is going to be 12 and X is going to  
**[31:08]** be small great  
**[31:11]** and now inside of that let's create  
**[31:13]** another div with the class name  
**[31:16]** Flex Flex Dash call cursor Dash pointer  
**[31:20]** like that and now if you click you're  
**[31:23]** actually not going to see anything  
**[31:24]** because we have not added any elements  
**[31:26]** here yet so in order to do that we're  
**[31:28]** gonna have to create another component  
**[31:30]** which is going to be called a menu item  
**[31:33]** so just open fragments like this inside  
**[31:35]** because we're going to need need it for  
**[31:37]** something later and you can just write  
**[31:39]** menu item like this  
**[31:41]** if we save we're going to get an error  
**[31:43]** so go back into components navbar and  
**[31:46]** create a new file menu item.vsx  
**[31:51]** and let's just return a dip for now and  
**[31:54]** let's go back into our user menu and  
**[31:57]** let's import menu item from dot slash  
**[32:00]** menu item right here at the top perfect  
**[32:04]** and now let's make sure that this menu  
**[32:06]** item is also a client component so use  
**[32:09]** client like this at the top and let's  
**[32:12]** add it an interface for this menu item  
**[32:14]** so interface menu item props is going to  
**[32:17]** accept an on click function which is an  
**[32:19]** empty void and it's also going to accept  
**[32:21]** a label which is a string now let's  
**[32:24]** assign these props so react functional  
**[32:26]** components and menu item procs like this  
**[32:28]** and we can extract them in this function  
**[32:31]** so on click and label perfect  
**[32:34]** now let's style this div  
**[32:37]** so class name  
**[32:41]** px-4 py-3 hover BG Dash neutral Dash 100  
**[32:48]** transition and font Dash semi bold and  
**[32:52]** inside the tip we're gonna use these  
**[32:54]** curly brackets to write label which we  
**[32:56]** have right here and we're also going to  
**[32:58]** add an on click function right here  
**[33:00]** which is going to use this on click prop  
**[33:02]** right here great now let's go back into  
**[33:05]** user menu and let's add some properties  
**[33:08]** here so for on click you can just write  
**[33:11]** an empty function for now  
**[33:13]** but for label you can say login like  
**[33:16]** that and once we click here we can see  
**[33:18]** that I have my little login option and  
**[33:20]** you can copy and paste this below and  
**[33:23]** just write sign up for the second one  
**[33:25]** great uh what these buttons are going to  
**[33:28]** do they are going to trigger models  
**[33:30]** which is something we are going to do in  
**[33:32]** the next part of this tutorial so before  
**[33:35]** we wrap this tutorial up I want to see  
**[33:37]** where we are with our structure so in  
**[33:40]** our app folder we have the new  
**[33:41]** components folder right here we have two  
**[33:45]** components Avatar and container inside  
**[33:47]** the very components folder but inside of  
**[33:50]** navbar we have logo menu item navbar  
**[33:53]** search and user menu now let's just go  
**[33:55]** through each of these components and  
**[33:57]** let's see if they have the use client  
**[33:58]** which we need at the top so logo has it  
**[34:01]** menu item has it navbar does not have it  
**[34:04]** so let's go ahead and add use client to  
**[34:07]** the nut bar  
**[34:09]** like that  
**[34:11]** search has use client user menu has used  
**[34:14]** client Avatar has used client and  
**[34:16]** container has use client great job you  
**[34:20]** just finished the UI for our navigation  
**[34:23]** and you can try and play around and see  
**[34:25]** how it works on mobile great good job  
**[34:31]** so in this part of the tutorial we're  
**[34:33]** going to create our register model but  
**[34:36]** before we go there I want to show you a  
**[34:38]** little bug that we have in our  
**[34:39]** application it's kind of hard to  
**[34:41]** reproduce but I figured away if I  
**[34:43]** refresh and start clicking on things you  
**[34:46]** can see that we have this unhandled  
**[34:47]** runtime error where text content does  
**[34:50]** not match server rendered HTML this is  
**[34:52]** also called a hydration error it is  
**[34:55]** something that I'm not 100 sure if it's  
**[34:57]** our mistake or a mistake in the  
**[34:59]** experimental app folder I saw a couple  
**[35:02]** of issues on GitHub regarding this and  
**[35:04]** it's not 100 been resolved whether this  
**[35:07]** is a developer mistake or something with  
**[35:09]** nex13 but these kind of things are to be  
**[35:12]** expected because app folder is still in  
**[35:14]** its experimental phase but don't worry I  
**[35:16]** found a way to fix this issue so we will  
**[35:19]** not be getting these errors either in  
**[35:21]** development or production so let's go  
**[35:24]** ahead  
**[35:25]** and let's close everything up if you  
**[35:26]** really want to reproduce it try and  
**[35:28]** refresh many times and while it's  
**[35:30]** loading try and click anywhere on the  
**[35:33]** page basically the interaction that we  
**[35:35]** are doing triggers an error for some  
**[35:37]** reason  
**[35:38]** so in order to fix this let's just  
**[35:40]** refresh one more time so everything is  
**[35:42]** fine and don't click anywhere so make  
**[35:44]** sure everything is clear and what I want  
**[35:46]** you to do is I want you to go into app  
**[35:48]** into components right here and create a  
**[35:50]** new file called clientonly.tsx  
**[35:55]** self client only is going to be inside  
**[35:57]** the root components not inside navbar  
**[36:00]** inside components right here let's name  
**[36:02]** it the client only like that and it's  
**[36:05]** actually going to do  
**[36:07]** it's going to check whether we are in  
**[36:09]** server side rendering or not so for that  
**[36:11]** we're going to have to use state so  
**[36:13]** const has mounted set has mounted  
**[36:18]** is going to be equal to use State and by  
**[36:22]** default it's going to be false you can  
**[36:24]** import use state from react right here  
**[36:26]** at the top and since we are using use  
**[36:28]** State this means that this component  
**[36:30]** needs to be a client component so make  
**[36:32]** sure you define use client in the first  
**[36:34]** line right here all right and now we're  
**[36:38]** going to use use effect as well  
**[36:40]** so the moment this component loads  
**[36:44]** that means that it has finished with the  
**[36:47]** server side rendering and it can be  
**[36:48]** mounted so let's just say set has  
**[36:50]** mounted to True right here and we're  
**[36:54]** going to add a conditional here if  
**[36:56]** it hasn't mounted so if  
**[36:59]** my bad has mounted like this return no  
**[37:04]** so if our application has not mounted  
**[37:08]** we're going to return now otherwise you  
**[37:11]** can open brackets like this just write a  
**[37:13]** fragment and just write children like  
**[37:16]** this we're gonna get an error because we  
**[37:18]** have not defined children so let's go  
**[37:19]** ahead and let's do that in this props  
**[37:21]** we're going to write children here and  
**[37:23]** for that we also need to write our  
**[37:25]** interface so interface client only props  
**[37:29]** it's gonna accept children which is a  
**[37:31]** type of react that react node and just  
**[37:35]** assign these values here so react exceed  
**[37:37]** is equal to client only props great so  
**[37:41]** now we have this component which can  
**[37:43]** serve as a wrapper around every  
**[37:45]** component that we want to protect from  
**[37:47]** this error of hydration so what I want  
**[37:51]** you to do is I want you to go into  
**[37:53]** layout.tsx right here and I want you to  
**[37:55]** wrap navbar with our client only  
**[37:58]** component so go ahead and write client  
**[38:01]** only which you can import from dot slash  
**[38:04]** components slash client only like this  
**[38:06]** and wrap our nav bar so yes wrap our  
**[38:09]** navbar inside client only and you can  
**[38:11]** save the file and now if you refresh you  
**[38:13]** can see it for a brief second our navbar  
**[38:15]** does not exist and that actually fixes  
**[38:18]** the issue we have you can see no matter  
**[38:20]** how many times I refresh or click on the  
**[38:22]** page I can no longer get the hydration  
**[38:24]** error so we just fixed this for both  
**[38:27]** development and production and we're  
**[38:29]** gonna use this client only to wrap any  
**[38:32]** of our client components which might  
**[38:34]** cause problems with hydration great and  
**[38:38]** one of those components is going to be  
**[38:40]** our model component so let's go ahead  
**[38:42]** and let's actually add this model  
**[38:44]** component inside this client only right  
**[38:46]** here let's save and let's solve this  
**[38:49]** model is not defined error right here so  
**[38:52]** for that we're going to go into  
**[38:53]** components and we're going to create a  
**[38:55]** new folder called models  
**[38:58]** inside these models create a new file  
**[39:00]** called  
**[39:01]** model.dsx right here  
**[39:05]** name it model like this  
**[39:08]** and just return an empty div for now and  
**[39:10]** now go back into your layout.tsx and  
**[39:13]** just import model from dot components  
**[39:15]** slash models slash model so our  
**[39:17]** structure now looks like components we  
**[39:20]** have models where we store our model  
**[39:21]** navbar where we have our navbar and  
**[39:23]** Avatar client only and container which  
**[39:26]** are in the root of components right here  
**[39:28]** great  
**[39:30]** and now what I want you to do is I want  
**[39:32]** you to create an interface for this  
**[39:34]** small topic so let's go ahead and write  
**[39:35]** interface model props which has the  
**[39:38]** following properties is open which is an  
**[39:40]** optional Boolean  
**[39:42]** on close  
**[39:43]** it is avoid  
**[39:45]** on submit  
**[39:47]** which is also a void idle which is an  
**[39:50]** optional string body which is an  
**[39:53]** optional react react element  
**[39:56]** Twitter which is also react.react  
**[39:59]** element  
**[40:02]** like that action label which is a  
**[40:06]** required string disabled  
**[40:09]** it is an optional Boolean  
**[40:12]** secondary action  
**[40:15]** which is an optional void  
**[40:18]** and secondary label which is an optional  
**[40:21]** string so let's go ahead and let's  
**[40:23]** assign these props right here so react  
**[40:25]** functional components is going to say  
**[40:27]** use this model props right here and  
**[40:29]** let's extract all of those props here so  
**[40:32]** it's open on close on submit title body  
**[40:37]** Hooter  
**[40:39]** action will disabled and secondary  
**[40:43]** action and secondary label like that  
**[40:45]** perfect  
**[40:47]** and now let's write some callbacks some  
**[40:50]** use effects and some states which are  
**[40:51]** going to be needed for our model so  
**[40:54]** let's go ahead and write show model and  
**[40:56]** set the show model which is going to be  
**[40:59]** controlled by use state which you can  
**[41:01]** import from react and the default value  
**[41:03]** is going to be false so you state has  
**[41:05]** been imported by react right here and  
**[41:07]** what does that mean if we use U state in  
**[41:09]** our app components that means we have to  
**[41:11]** Define it as use client at the top so  
**[41:14]** very important make sure you define this  
**[41:17]** as use client all right  
**[41:20]** uh below this let's go ahead and let's  
**[41:23]** write a use effect function so use  
**[41:25]** effect which you can also import from  
**[41:27]** react right here at the top it's going  
**[41:29]** to do the following function make sure  
**[41:32]** you add an empty dependency array here  
**[41:34]** and just write set show model  
**[41:37]** and we are going to assign this is open  
**[41:40]** prop right here and since we added this  
**[41:43]** is open prop right here we have to put  
**[41:45]** it in this um  
**[41:47]** uh dependency area right here and we  
**[41:49]** have a small error here in order to fix  
**[41:52]** that we are also going to use is open in  
**[41:54]** the default use State value right here  
**[41:57]** so make sure that is open is the default  
**[41:59]** value of use state which controls the  
**[42:02]** show model and set show model right here  
**[42:04]** Perfect all right now let's write our  
**[42:07]** handle close function so go ahead and  
**[42:10]** write const handle close  
**[42:13]** is equal to use callback  
**[42:19]** and inside first things first we're  
**[42:21]** going to check whether the model is  
**[42:22]** disabled so if the model is disabled  
**[42:25]** we're just going to break the function  
**[42:26]** and not allow anything to happen once we  
**[42:28]** click on the close button otherwise  
**[42:30]** we're going to turn our local Sideshow  
**[42:33]** model to false so set show model is  
**[42:35]** going to be false like this and then  
**[42:37]** we're going to open a timeout set  
**[42:39]** timeout  
**[42:42]** which is going to be last for 300  
**[42:45]** milliseconds and then it's gonna call on  
**[42:48]** close like this so let's fill our  
**[42:50]** dependency Ray we need disabled and we  
**[42:53]** need on close like that so why are we  
**[42:55]** doing this set imod why not just call  
**[42:57]** the on close which is uh also going to  
**[43:00]** change the show model at one point well  
**[43:02]** because we are going to add some  
**[43:03]** animations which are going to take  
**[43:04]** exactly 300 milliseconds to to do so  
**[43:07]** that's why we want to delay the on close  
**[43:09]** so it doesn't break our nice animation  
**[43:11]** of opening and closing the model so that  
**[43:13]** is the only reason why we are doing this  
**[43:15]** now let's write our submit function so  
**[43:18]** const handle submit use callback  
**[43:25]** and what this callback is going to do is  
**[43:27]** also check if the model is disabled in  
**[43:31]** that case it's going to break the  
**[43:32]** function otherwise we're going to call  
**[43:34]** on Summit like that and just make sure  
**[43:37]** you fill the dependency array with  
**[43:38]** disabled and on submit Perfect all right  
**[43:42]** and now let's write some uh functions  
**[43:45]** for our secondary action which will most  
**[43:47]** likely be a previous and the next button  
**[43:49]** in our model so const handle secondary  
**[43:53]** action is also use callback  
**[43:57]** foreign  
**[43:59]** and we're going to check whether the  
**[44:01]** function is disabled or if we don't have  
**[44:04]** a secondary action at all so if disabled  
**[44:06]** or if we don't have a secondary action  
**[44:09]** at all in that case we can just break  
**[44:11]** the function no point in doing anything  
**[44:12]** forward but if it's not disabled and if  
**[44:15]** it has a secondary action we can just  
**[44:17]** execute the secondary action right here  
**[44:19]** and make sure you add disabled and  
**[44:21]** secondary action to your list of  
**[44:24]** dependency arrays great and now we're  
**[44:26]** going to do conditional here so if  
**[44:29]** is not open meaning exclamation point is  
**[44:32]** open we're going to return the null  
**[44:36]** like that perfect  
**[44:39]** and for that to work we now have to go  
**[44:41]** back into layout.tsx and for now this is  
**[44:44]** just temporarily here we will replace  
**[44:46]** this with actual login models and rent  
**[44:48]** models in search models but for now I  
**[44:50]** want you to see how and why we are  
**[44:53]** styling this model component so just to  
**[44:56]** make sure it's opened just put is open  
**[44:58]** like this this defaults to true so  
**[45:01]** writing is open like this is the same  
**[45:03]** thing as writing this so no point in  
**[45:05]** doing that you can just write is open  
**[45:07]** like that and now go back  
**[45:09]** into your components models model that  
**[45:12]** TSX right here and let's get into  
**[45:14]** styling this component so I'm going to  
**[45:16]** replace these dips with an empty  
**[45:18]** fragment right here because not all of  
**[45:20]** them are going to be under the same  
**[45:21]** apparent so open a div right here and  
**[45:24]** let's write some of the first class  
**[45:26]** names here so class name  
**[45:28]** is going to have justify Dash Center  
**[45:31]** item slash Center Flex overflow Dash x  
**[45:35]** dash hidden overflow  
**[45:38]** open my back flow Dash Y dash Auto fixed  
**[45:43]** inset-0  
**[45:46]** sorry incept Dash 0 like that Z dash 50  
**[45:50]** outline Dash none  
**[45:53]** Focus  
**[45:55]** outline Dash none as well  
**[45:58]** and BG Dash neutral Dash  
**[46:02]** 800-70 so slash 70 will reduce the  
**[46:05]** opacity of this background to 70 percent  
**[46:07]** perfect  
**[46:09]** uh and and of course I made a mistake  
**[46:12]** it's not natural it is neutral so make  
**[46:16]** sure it's neutral and now that I've  
**[46:17]** saved this you can see how our  
**[46:19]** background has faded a bit you can  
**[46:21]** change this to Red for example and you  
**[46:22]** can see the same effect but we want to  
**[46:25]** use neutral for our case because it just  
**[46:27]** looks better all right now inside of  
**[46:30]** that let's write another div  
**[46:32]** which is going to have the following  
**[46:35]** class names  
**[46:38]** relative  
**[46:40]** W Dash u m d w Dash or slash six  
**[46:46]** LG w-3 slash six  
**[46:50]** Excel W Dash two slash fifths sorry  
**[46:54]** two-fifths  
**[46:57]** my six  
**[46:59]** NX Auto H dash pool LDH Auto and mdh  
**[47:05]** Alto as well so what we Define here are  
**[47:08]** different uh width settings for our  
**[47:11]** model regarding on whether we're  
**[47:12]** watching on a medium screen large screen  
**[47:14]** or extra large screen or if we are on  
**[47:16]** mobile we just want to fill the entire  
**[47:18]** screen Perfect all right now let's go  
**[47:22]** ahead and let's enter this element  
**[47:24]** inside and I'm gonna give it a name here  
**[47:26]** I'm gonna give it a comment so it's  
**[47:28]** easier for us to navigate so the element  
**[47:30]** which we are going to write inside of  
**[47:32]** here is named content so that's what I'm  
**[47:35]** going to write a comment for you don't  
**[47:37]** have to do this but I think it's quite  
**[47:38]** useful to navigate now let's open a div  
**[47:41]** here our content div and let's write a  
**[47:44]** class name which is going to be  
**[47:45]** conditional so we're going to open this  
**[47:48]** curly brackets and we're gonna write  
**[47:50]** template little strings inside and first  
**[47:53]** things first we're going to write  
**[47:54]** translate we're going to write duration  
**[47:57]** 300 you remember this number 300 well  
**[48:00]** that's by how much we delay closing our  
**[48:03]** model because we want this animation to  
**[48:05]** play that's why we say duration 300 here  
**[48:08]** and h-4 and now we're gonna add this  
**[48:12]** conditional show model so if it's open  
**[48:15]** Translate Dash Y is going to be zero but  
**[48:19]** if it's closed it's going to translate  
**[48:21]** Dash y full like this all right and you  
**[48:25]** can copy and paste this below and we're  
**[48:27]** gonna do the same thing for opacity so  
**[48:29]** if it's open the opacity is going to be  
**[48:31]** 100 so the model is visible but if it's  
**[48:33]** not opacity is going to go down to zero  
**[48:37]** great and now let's enter this content  
**[48:40]** right here and let's write another div  
**[48:43]** inside and let's give it some class  
**[48:45]** names  
**[48:48]** so translate H dash full LGH Auto  
**[48:54]** mdh Alto boulder dash zero rounded LG  
**[49:00]** Shadow Dash LG relative  
**[49:05]** Flex Flex slash call  
**[49:08]** W Dash full BG Dash white outline Dash  
**[49:13]** none Focus outline Dash none as well all  
**[49:18]** right and inside of that we're gonna  
**[49:21]** create our first visible element here so  
**[49:22]** don't worry we're soon gonna start  
**[49:24]** seeing things here and I want to give a  
**[49:26]** comment here as well this is going to be  
**[49:28]** called a header  
**[49:30]** so let's open and let's write our header  
**[49:33]** component here so write a div right here  
**[49:35]** and give it the following class names  
**[49:39]** blacks items Dash Center up  
**[49:43]** scrolled a bit too far my bad so items  
**[49:45]** Dash Center p dash six rounded Dash D so  
**[49:49]** only rounded on the top justify Dash  
**[49:51]** Center relative Warrior Dash b square  
**[49:55]** brackets one pixel like that and you can  
**[49:57]** see we have a nice little header here  
**[49:59]** great job and now inside of that I'm  
**[50:02]** gonna add a close button so I'm going to  
**[50:04]** use the button element for that because  
**[50:06]** it's the semantic proper thing to do and  
**[50:08]** I'm going to give it some class names  
**[50:09]** here so class name it's going to be p-1  
**[50:13]** border Dash zero hover opacity Dash 70  
**[50:17]** transition  
**[50:19]** absolute and left-9 great  
**[50:23]** and inside of that I'm gonna use an icon  
**[50:25]** IO MD close and I'm going to give it a  
**[50:29]** size  
**[50:30]** of 18 and we have to import this iom the  
**[50:34]** close at the top of our component right  
**[50:36]** here so import IO and we close from  
**[50:39]** react Dash icon slash i o like that and  
**[50:42]** now we can come back and you can save  
**[50:44]** and you see we have a little close icon  
**[50:47]** right here now of course we have to give  
**[50:49]** it an on close function so on close it's  
**[50:52]** going to call our handle close method we  
**[50:55]** have uh sorry not on close my bad on  
**[50:58]** click so our button is going to have an  
**[51:00]** on click function which is going to call  
**[51:02]** the handle close which we have defined  
**[51:04]** right here perfect  
**[51:07]** great so we have our close uh button and  
**[51:12]** now below that let's add another div  
**[51:14]** right here which is gonna have the  
**[51:16]** following class name  
**[51:18]** text Dash LG font semi bulb and inside  
**[51:22]** for now you can just write something to  
**[51:24]** see so login model for example and you  
**[51:27]** can see how that is going to look like  
**[51:28]** but we are not going to hard code it we  
**[51:30]** are going to use our prop title here so  
**[51:33]** if I say nothing is going to appear  
**[51:35]** because of course the title is empty if  
**[51:38]** you want to you can go into your layout  
**[51:40]** DSX and add a title right here which is  
**[51:42]** going to say hello world like that and  
**[51:45]** then that is going to appear here  
**[51:47]** great let's continue developing uh our  
**[51:50]** title right here so just below this div  
**[51:54]** right here  
**[51:55]** we're gonna write uh our body so I'm  
**[51:58]** going to add a comment for our body  
**[52:00]** right here and all I'm gonna do here is  
**[52:02]** I'm going to use the body element which  
**[52:04]** we will pass from other uh components  
**[52:07]** and let's give it a class name of  
**[52:09]** relative  
**[52:11]** e-6  
**[52:12]** and flex Dash Auto  
**[52:15]** great and now you can see we have space  
**[52:16]** for our body element right here all  
**[52:19]** right and now below that I'm gonna  
**[52:21]** create our footer which is going to be  
**[52:24]** uh pretty similar but it's also going to  
**[52:26]** have some actions inside so the div the  
**[52:30]** class name for our footer is going to be  
**[52:32]** uh Plex Flex call gap-2 mp-6 like that  
**[52:37]** all right  
**[52:39]** and inside we're gonna have an inner div  
**[52:41]** which is going to have a class name  
**[52:44]** of flex Flex Dash row iPhone Center  
**[52:49]** and gap-4 and W Dash full like that  
**[52:53]** great  
**[52:55]** and first thing I want to do is I want  
**[52:57]** to add an empty button here for now and  
**[53:00]** of course we're going to get an error  
**[53:01]** because we do not have this element so  
**[53:04]** when I save we're going to get an error  
**[53:06]** because button does not exist all right  
**[53:09]** so let's go and let's go into our  
**[53:11]** components let's close everything and in  
**[53:14]** our components create a new file called  
**[53:16]** button.dsx great and let's just name it  
**[53:20]** button  
**[53:22]** and all it's going to do now is return  
**[53:24]** an empty button function for now so I  
**[53:27]** can go back into my model right here and  
**[53:29]** I can import this button from button  
**[53:31]** right here at the top so import button  
**[53:33]** from dot dot slash button like that and  
**[53:36]** if you save the error is gone great job  
**[53:39]** all right so we're going to continue to  
**[53:41]** work in our button now so make sure you  
**[53:44]** go into components button right here and  
**[53:47]** let's create an interface for this  
**[53:48]** button first so interface button props  
**[53:52]** it's going to take a label which is the  
**[53:54]** string it's going to take on click  
**[53:56]** element which accepts an event which is  
**[53:58]** a type of react that mouse event  
**[54:01]** which in open pointing brackets inside  
**[54:04]** is going to accept an HTML button  
**[54:07]** element like that and it's going to  
**[54:09]** return avoid uh it's going to have a  
**[54:12]** disabled property which is an optional  
**[54:13]** Boolean  
**[54:15]** it's going to have an outline property  
**[54:16]** which is also an optional Boolean it's  
**[54:19]** going to have a small property which is  
**[54:21]** also an optional Boolean and lastly it's  
**[54:22]** going to have an icon which is an  
**[54:24]** optional type of Icon type which you can  
**[54:27]** import from react Dash icons because  
**[54:29]** we're going to use that to add an  
**[54:31]** optional icon to this button whether we  
**[54:33]** need it so let's assign these procs here  
**[54:36]** button rocks like that and let's extract  
**[54:39]** all of these values label on click  
**[54:42]** disable outline small icon like that  
**[54:46]** great  
**[54:48]** and now let's style our button right  
**[54:51]** here so I'm gonna expand this and first  
**[54:53]** thing I'm gonna add is a label inside of  
**[54:55]** this button and to see what we're doing  
**[54:58]** let's go into our model right here and  
**[55:00]** let's write label uh for now we can say  
**[55:02]** my button like this all right and you  
**[55:05]** can see we have a button which is not  
**[55:07]** styled at the moment but we're gonna fix  
**[55:09]** that so go back back into button.phsx  
**[55:12]** and let's give it some styles  
**[55:14]** so class name  
**[55:16]** it's actually going to be a conditional  
**[55:19]** class name so open template literal  
**[55:21]** strings like this inside curly brackets  
**[55:24]** and let's write some static Styles first  
**[55:26]** so relative  
**[55:28]** disabled  
**[55:31]** opacity-70 disabled cursor Dash not Dash  
**[55:35]** allowed  
**[55:37]** rounded LG over opacity Dash 80  
**[55:43]** transition  
**[55:46]** and W Dash cool  
**[55:48]** you can see some changes have started to  
**[55:51]** appear on our button but still nothing  
**[55:52]** too visible yet but that's gonna change  
**[55:55]** now so write a conditional outline  
**[55:58]** so if we select an outline prop for our  
**[56:01]** button we're gonna give it a style of BG  
**[56:03]** white otherwise by default it's going to  
**[56:05]** be BG Dash rows Dash 500 great so we  
**[56:09]** have added color to our button clicking  
**[56:11]** copy and paste this two more times so  
**[56:14]** for the second one we're not going to  
**[56:16]** change the background we're going to  
**[56:17]** change the border to Black  
**[56:19]** otherwise we're going to use border Dash  
**[56:22]** rows 500 so both background and Border  
**[56:25]** are the same for the default button but  
**[56:27]** core outline background is going to be  
**[56:29]** white and border is going to be black  
**[56:31]** all right and for the third option right  
**[56:33]** here we're going to change the text to  
**[56:36]** Black  
**[56:37]** but if we are using the default button  
**[56:39]** text is going to be white so it  
**[56:41]** contrasts uh the red color nicely great  
**[56:46]** all right and now let's uh do some  
**[56:48]** conditionals for the small option so if  
**[56:51]** you select the small option we're going  
**[56:53]** to use py-1 but on a regular button it's  
**[56:56]** going to be  
**[56:57]** py-3 like that you can see how it  
**[57:00]** expanded now we're also going to change  
**[57:02]** the text size for the small option so  
**[57:04]** text.s and on small  
**[57:07]** and text MD on large ones I can copy and  
**[57:10]** paste the small again and at this time  
**[57:12]** we're going to change font light if the  
**[57:16]** option of the button is small  
**[57:18]** otherwise font Dash semi-evolved like  
**[57:21]** that and last thing we're going to  
**[57:22]** change is the border so on small buttons  
**[57:25]** border is going to have a one pixel  
**[57:28]** width  
**[57:30]** and on large ones what is going to be 2  
**[57:33]** like that so you can see we have my  
**[57:35]** button right here and you can go back  
**[57:37]** into model.tsx and you can play around  
**[57:39]** and you can write outline for example  
**[57:40]** and you can see how that makes it the  
**[57:42]** secondary button or you can write small  
**[57:45]** you can see how that makes it a small  
**[57:46]** button or you can mix and match outline  
**[57:49]** and small to see how that would look  
**[57:50]** great but for now you can just leave it  
**[57:52]** default like this  
**[57:54]** and now I just want to add the option to  
**[57:58]** add an icon here so just here you can  
**[58:00]** add a conditional icon  
**[58:02]** now where do we get this icon for well  
**[58:04]** we have to create an alias from this  
**[58:06]** prop so just write icon like this and  
**[58:08]** then we're going to use this icon option  
**[58:10]** here  
**[58:11]** so icon and put the conditional right  
**[58:14]** here and we're just going to render the  
**[58:16]** very same icon which is a self-closing  
**[58:19]** tag it's going to have a size of 24 and  
**[58:22]** a class name is going to be absolute  
**[58:25]** left-4 top Dash three and we're gonna  
**[58:28]** see this when we use uh Google uh icon  
**[58:31]** for example if you really want to see  
**[58:34]** how this look you can add an iPhone here  
**[58:36]** for example let's say we we use iom the  
**[58:38]** close here so I'm going to add this here  
**[58:40]** for example and you can see how it added  
**[58:43]** the icon on the left side here but this  
**[58:46]** is just an example of course uh great  
**[58:48]** and that finishes our button one thing  
**[58:52]** we have to do for our button is add the  
**[58:54]** on click and disabled elements here so  
**[58:57]** make sure you add on click on click and  
**[59:01]** disabled disabled like this and also  
**[59:05]** make sure you turn this into a client  
**[59:08]** component so use client at the top very  
**[59:11]** important we don't want to import server  
**[59:13]** components into our client components  
**[59:15]** great so that's it for the button one  
**[59:18]** more time confirm that you have added  
**[59:19]** eu's client and confirmed that you used  
**[59:21]** all of the props that we passed into the  
**[59:24]** button good job now let's go back into  
**[59:27]** our model and let's uh actually uh  
**[59:30]** create a proper way to display these  
**[59:33]** buttons right here so  
**[59:35]** this is going to be our primary action  
**[59:37]** button and it's going to accept the  
**[59:39]** following props it's gonna accept  
**[59:41]** disabled which is going to be controlled  
**[59:43]** on the general disabled prop uh we're  
**[59:45]** going to have a label which is going to  
**[59:47]** be from action label  
**[59:50]** and we're gonna have on click which is  
**[59:52]** going to trigger handle submit function  
**[59:55]** great so now because we have no action  
**[59:57]** label nothing is displayed in this model  
**[59:59]** but again you can try it out in layout  
**[1:00:01]** that TSX you can add action label for  
**[1:00:03]** example and say submit  
**[1:00:05]** and you can see how it's passed through  
**[1:00:07]** the model to our button right here great  
**[1:00:11]** so let's go back into our model.tsx  
**[1:00:13]** right here and we're going to add  
**[1:00:15]** another button  
**[1:00:17]** right above this button  
**[1:00:20]** but this one is going to be a bit  
**[1:00:22]** different because it's gonna have some  
**[1:00:24]** different options so disabled is still  
**[1:00:26]** going to follow disabled a label is  
**[1:00:28]** gonna follow secondary action label  
**[1:00:34]** uh I'm gonna rename this so we named it  
**[1:00:36]** secondary label  
**[1:00:37]** I want to name it the secondary action  
**[1:00:39]** label so  
**[1:00:41]** secondary action label like that  
**[1:00:47]** make sure it's named secondary action  
**[1:00:49]** label it doesn't really matter I just  
**[1:00:50]** want to be consistent if you want to use  
**[1:00:52]** secondary label you can do that as well  
**[1:00:53]** but I'm going to use a secondary action  
**[1:00:55]** label to follow this action label  
**[1:00:57]** principle right here so make sure you  
**[1:00:59]** just use a secondary action label here  
**[1:01:03]** as well great now it's throwing us an  
**[1:01:05]** error because there is a possibility  
**[1:01:06]** that secondary action label is uh not  
**[1:01:09]** available but before we fix that let's  
**[1:01:12]** just change the on click of this upper  
**[1:01:13]** button to handle secondary action like  
**[1:01:17]** that and now we're going to  
**[1:01:18]** conditionally render it so we're only  
**[1:01:20]** going to render it if secondary but  
**[1:01:22]** sorry before we do that we also have to  
**[1:01:24]** add outline to this button as well  
**[1:01:27]** because it's going to be secondary all  
**[1:01:28]** right and now we can write a conditional  
**[1:01:30]** which is going to render this button and  
**[1:01:31]** that conditional is the secondary action  
**[1:01:33]** and secondary action label and and now  
**[1:01:37]** we can open the parenthesis  
**[1:01:39]** and we can wrap this button inside and  
**[1:01:42]** of course close the conditional like  
**[1:01:44]** that  
**[1:01:46]** great uh so what we're gonna do now is  
**[1:01:49]** we're gonna create our login model which  
**[1:01:51]** is gonna use both of these buttons and  
**[1:01:54]** all of these options right here great so  
**[1:01:56]** let's go ahead and let's close  
**[1:01:58]** everything up for now  
**[1:02:00]** uh sorry I said login model we're going  
**[1:02:03]** to create our register model first so  
**[1:02:06]** before we do that I want to create a  
**[1:02:09]** hooks folder right here  
**[1:02:12]** and inside of that we're going to create  
**[1:02:13]** use register model.ts  
**[1:02:16]** and for that we're going to need another  
**[1:02:18]** package so go ahead and shut down your  
**[1:02:20]** application and write npm install to  
**[1:02:22]** stand  
**[1:02:26]** great and make sure you run npm run web  
**[1:02:29]** again  
**[1:02:30]** and also make sure you refresh your  
**[1:02:32]** application immediately after you run  
**[1:02:34]** npm run Dev and make sure it compiles  
**[1:02:36]** and loads because there is a chance that  
**[1:02:38]** if you don't refresh it's not going to  
**[1:02:40]** show you the latest updates great so  
**[1:02:42]** it's refreshed and I can safely close my  
**[1:02:43]** terminal now so in this use register  
**[1:02:47]** model hook right here which we created  
**[1:02:49]** in app hooks folder here you can import  
**[1:02:51]** this shot create like this  
**[1:02:56]** from to stand  
**[1:02:57]** and now we're going to create our store  
**[1:02:59]** interface so interface register model  
**[1:03:03]** store is going to have the option is  
**[1:03:05]** open which is a Boolean it's going to  
**[1:03:07]** have the option uh on open  
**[1:03:10]** uh which is a void and the same function  
**[1:03:13]** is going to be on closed like that great  
**[1:03:16]** and now let's just write const use  
**[1:03:18]** register model is equal to create  
**[1:03:23]** like this which is going to use the  
**[1:03:25]** register model store so we give it a  
**[1:03:27]** typo to this create function here and  
**[1:03:30]** just open the function open another  
**[1:03:32]** function  
**[1:03:33]** and extract this set property open  
**[1:03:36]** parenthesis and open an object inside  
**[1:03:38]** the object is going to have is open to  
**[1:03:41]** pulse  
**[1:03:42]** on open  
**[1:03:44]** it's going to be a function which is  
**[1:03:46]** going to use the set property to set a  
**[1:03:49]** different object which is going to be is  
**[1:03:50]** open to true  
**[1:03:52]** and you can already guess what on close  
**[1:03:54]** is going to do so on close is going to  
**[1:03:56]** be the same thing as an open accept is  
**[1:03:58]** open is going to be false like that  
**[1:04:00]** perfect  
**[1:04:02]** and make sure you export the default use  
**[1:04:05]** register model like that great and now  
**[1:04:09]** we can go ahead and go into our  
**[1:04:12]** uh components models and create a new  
**[1:04:16]** file register model.vsx  
**[1:04:20]** register  
**[1:04:22]** model like this and let's just return an  
**[1:04:24]** empty div and before we continue let's  
**[1:04:27]** close everything up and let's go into  
**[1:04:28]** app layout.dsx and let's remove this  
**[1:04:31]** model from here and let's use our  
**[1:04:33]** register model like this and make sure  
**[1:04:36]** it is inside this client only wrapper  
**[1:04:39]** because model is value models are very  
**[1:04:42]** interactive and they will definitely  
**[1:04:43]** break the hydration and you can remove  
**[1:04:45]** the model import which we only used to  
**[1:04:48]** see how we are styling our model so now  
**[1:04:50]** it's going to go away but don't worry  
**[1:04:52]** we're gonna fix that in just a moment  
**[1:04:55]** so let's go back into our register model  
**[1:04:58]** so go into components models register  
**[1:05:01]** model right here  
**[1:05:02]** and let's add some imports so first use  
**[1:05:05]** spline right here and now we're going to  
**[1:05:07]** need axis so import axis from axios  
**[1:05:10]** which we don't have at the moment so I'm  
**[1:05:13]** gonna shut down my application  
**[1:05:15]** and I'm going to run npm install axios  
**[1:05:20]** don't close the terminal yet because we  
**[1:05:22]** are going to need some more packages  
**[1:05:23]** here so after that let's import  
**[1:05:27]** AI if you feel  
**[1:05:30]** GitHub from we have Dash icons slash AI  
**[1:05:34]** like this  
**[1:05:35]** and now let's after that let's import FC  
**[1:05:39]** 30 F lowercase C Google ROM react Dash  
**[1:05:45]** item slash FC  
**[1:05:47]** and let's import  
**[1:05:50]** use callback  
**[1:05:52]** and use state from react like that  
**[1:05:57]** and let's import  
**[1:05:59]** build values  
**[1:06:01]** submit Handler  
**[1:06:04]** and use form from react Dash hook dash  
**[1:06:09]** one so that's going to be another  
**[1:06:10]** package that we are going to need to use  
**[1:06:13]** and just below that let's import use  
**[1:06:16]** register model from App slash hooks use  
**[1:06:19]** register model now let's go ahead and  
**[1:06:21]** let's run npm install react Dash hook  
**[1:06:23]** Dash form  
**[1:06:26]** great and now go ahead uh let's just  
**[1:06:29]** check if the types are okay okay so  
**[1:06:31]** everything is okay and you can just go  
**[1:06:33]** ahead and run npm run Dev again  
**[1:06:35]** and again make sure you refresh your  
**[1:06:37]** page  
**[1:06:39]** great after the page has refreshed you  
**[1:06:42]** can just close the terminal and let's  
**[1:06:43]** get to actually using all of these  
**[1:06:45]** Imports right here so I imported use  
**[1:06:47]** register model from add sign slash app  
**[1:06:49]** slash hooks use register model if you  
**[1:06:52]** don't if you want to you can also use  
**[1:06:53]** the dot dot uh abbreviation of that it's  
**[1:06:57]** like this but I'm gonna stay with my ad  
**[1:06:59]** sign right here  
**[1:07:01]** all right so first things first we're  
**[1:07:03]** gonna add this register model so  
**[1:07:05]** register model is going to be equal to  
**[1:07:07]** use register model like this we're gonna  
**[1:07:09]** get our controls from that now let's add  
**[1:07:12]** our login States const is loading set is  
**[1:07:16]** loading  
**[1:07:17]** use state  
**[1:07:19]** by default is going to be false all  
**[1:07:22]** right and now I'm going to write our use  
**[1:07:25]** form here so cons we're going to have  
**[1:07:28]** register we're gonna have handle submit  
**[1:07:31]** we're gonna have one state from which we  
**[1:07:34]** are going to extract errors like that  
**[1:07:36]** which is all going to be equal from use  
**[1:07:38]** form  
**[1:07:40]** which is in pointy brackets going to  
**[1:07:42]** accept this field values type that we  
**[1:07:45]** have imported from react hook form like  
**[1:07:47]** that and it's going to be a function  
**[1:07:49]** which is going to have an object of  
**[1:07:51]** default values in which we're going to  
**[1:07:53]** set our default values and those are  
**[1:07:55]** name  
**[1:07:56]** email  
**[1:07:58]** and password  
**[1:08:00]** so we have established our form control  
**[1:08:02]** with this function great  
**[1:08:05]** now I'm going to write our uh on submit  
**[1:08:09]** function cell const on submit is going  
**[1:08:12]** to be a type of submit Handler  
**[1:08:16]** which we have also imported from react  
**[1:08:18]** hook form right here so on submit is a  
**[1:08:21]** type of submit Handler which is also  
**[1:08:22]** going to work with field values the same  
**[1:08:25]** way this use form is working with them  
**[1:08:27]** and it's going to accept some data so  
**[1:08:29]** data and just open a function like this  
**[1:08:34]** and what we're going to do here is we're  
**[1:08:36]** going to set set is loading true like  
**[1:08:39]** that and then we're gonna initiate an  
**[1:08:41]** axios postcode to the register endpoint  
**[1:08:43]** which we're going to create in the next  
**[1:08:45]** part of this tutorial so for now we're  
**[1:08:47]** only going to write in the UI but we can  
**[1:08:49]** still write this axis post so axis that  
**[1:08:52]** post is going to go to slash API slash  
**[1:08:55]** register  
**[1:08:56]** and it's going to send data great we can  
**[1:08:59]** just safely pass this data because we  
**[1:09:02]** know that data is filled values which is  
**[1:09:04]** name email and password so this saves us  
**[1:09:06]** a lot of time and before we write a  
**[1:09:09]** semicolon here we're going to use the  
**[1:09:12]** dot then option here  
**[1:09:15]** we're going to open a function  
**[1:09:18]** and what we're going to do for now is  
**[1:09:19]** just register model  
**[1:09:21]** dot on close so we're going to close  
**[1:09:23]** this register model which we're working  
**[1:09:25]** with if we have successfully registered  
**[1:09:27]** great then we're going to write dot  
**[1:09:29]** catch error  
**[1:09:32]** and for now we're going to console log  
**[1:09:34]** error like that  
**[1:09:36]** and finally  
**[1:09:40]** we're going to turn off loading so set  
**[1:09:42]** is loading is going to be paused like  
**[1:09:45]** that great and that's all we need for on  
**[1:09:46]** submit for now but before we execute it  
**[1:09:49]** we will actually need to wrap it in this  
**[1:09:51]** handle submit from use form but we're  
**[1:09:53]** gonna get to that part uh all right  
**[1:09:57]** and now let's go ahead uh and let's  
**[1:09:59]** actually uh change this div to a model  
**[1:10:03]** state so go ahead and write model like  
**[1:10:05]** this which you can import from dot slash  
**[1:10:08]** model because they are in the same  
**[1:10:10]** folder right here all right it is a  
**[1:10:13]** self-closing tag and we're going to add  
**[1:10:15]** some of the fields right here so it's  
**[1:10:17]** going to be disabled if it's loading so  
**[1:10:19]** if we are submitting and that means that  
**[1:10:22]** we are loading something so we don't  
**[1:10:23]** want the user to be able to change  
**[1:10:24]** anything in this form all right  
**[1:10:27]** is open is going to be triggered from  
**[1:10:30]** register model that is open  
**[1:10:33]** why does this register model have is  
**[1:10:35]** open well register model is this hook  
**[1:10:38]** use register model which we have defined  
**[1:10:40]** right here and it has options is open  
**[1:10:42]** and on open and unclose options great  
**[1:10:45]** so  
**[1:10:46]** next thing is going to have it's going  
**[1:10:47]** to have a title which is register  
**[1:10:50]** is going to have an action label which  
**[1:10:53]** is continue it's going to have an on  
**[1:10:55]** close which is register model  
**[1:10:59]** that on close like that with the  
**[1:11:02]** lowercase l  
**[1:11:04]** is going to have an on submit function  
**[1:11:06]** which is handle subnet open parenthesis  
**[1:11:09]** and inside right on submit so that's  
**[1:11:12]** what I was talking about when I said  
**[1:11:13]** that we're going to need to use this  
**[1:11:14]** handle submit  
**[1:11:16]** um to wrap this on submit function right  
**[1:11:19]** here all right  
**[1:11:21]** and it can actually save this now now  
**[1:11:24]** what is the problem why are we not  
**[1:11:25]** seeing anything well that is because if  
**[1:11:27]** you go into uh hooks use register model  
**[1:11:31]** is open is false by default but if you  
**[1:11:34]** change it to true  
**[1:11:36]** you can see that we have our register  
**[1:11:38]** model right here but we don't have to  
**[1:11:39]** change this like that so just revert  
**[1:11:42]** this to false and let's actually add  
**[1:11:44]** this on open function to our user menu  
**[1:11:47]** once we click on sign up so in order to  
**[1:11:50]** do that let's go into let's go and close  
**[1:11:53]** everything let's go into app components  
**[1:11:56]** enough bar and let's go into user menu  
**[1:11:58]** right here and let's scroll all the way  
**[1:12:01]** down until we see this sign up right  
**[1:12:04]** here and this is where we're going to  
**[1:12:06]** add our function so go to the top right  
**[1:12:09]** here and just write const register model  
**[1:12:12]** is equal to use register model like that  
**[1:12:16]** from slash app hooks use register model  
**[1:12:19]** and now we're going to use this register  
**[1:12:21]** model in this sign up right here  
**[1:12:23]** register model dot on open like that and  
**[1:12:27]** now if you go and click on sign up you  
**[1:12:30]** can see how nicely our model uh we see  
**[1:12:33]** you can see how what a nice navigation  
**[1:12:34]** we've made because of that duration that  
**[1:12:36]** I was talking about on open and both on  
**[1:12:39]** close a very nice animation so keep it  
**[1:12:42]** open for now because we're gonna add  
**[1:12:43]** some more stuff in this model  
**[1:12:46]** so let's go ahead and let's close  
**[1:12:48]** everything up and let's go into app  
**[1:12:50]** let's go into components models register  
**[1:12:52]** model right here if you remember our  
**[1:12:55]** model accepts two more fields and that  
**[1:12:56]** is body and footer so let's write our  
**[1:12:59]** body content first so for that let's  
**[1:13:02]** create a constant body content like this  
**[1:13:06]** and we're gonna write a div we're just  
**[1:13:08]** going to have a class name  
**[1:13:10]** of flex Flex slash call and GAP Dash  
**[1:13:13]** four and we're gonna pass this body  
**[1:13:15]** content sorry buddy  
**[1:13:18]** and we're gonna pass the body content  
**[1:13:20]** variable like this  
**[1:13:22]** and if you actually say hello model  
**[1:13:24]** buddy  
**[1:13:26]** you can see that we have accessed our  
**[1:13:28]** model body great job okay so the first  
**[1:13:32]** component we're going to write here is  
**[1:13:33]** the heading component which is something  
**[1:13:35]** we're gonna have to create so go ahead  
**[1:13:36]** and write heading  
**[1:13:39]** like this and if you save we're gonna  
**[1:13:41]** get an error so  
**[1:13:43]** let's go into our components and let's  
**[1:13:46]** create a new file heading that's the SX  
**[1:13:50]** let's name it heading  
**[1:13:52]** and we're just going to return a div and  
**[1:13:55]** I want you to go back into models  
**[1:13:57]** register model and just import this  
**[1:13:59]** heading so we fix this ugly looking  
**[1:14:01]** error so you can import heading from dot  
**[1:14:03]** of Slash heading here in register model  
**[1:14:06]** create no error and just make sure you  
**[1:14:09]** open your register model right here so  
**[1:14:12]** you can go into the user menu and click  
**[1:14:13]** sign up like that and let's go and write  
**[1:14:16]** some code in this newly created heading  
**[1:14:18]** component so before we start let's mark  
**[1:14:21]** it as use client because because it's  
**[1:14:22]** going to be used in client components  
**[1:14:24]** and let's create an interface for it so  
**[1:14:26]** interface  
**[1:14:28]** heading crops is going to accept a title  
**[1:14:30]** which is a string  
**[1:14:32]** subtitle which is an optional string  
**[1:14:36]** Center which is an optional Boolean  
**[1:14:39]** like that and let's assign this props  
**[1:14:42]** right here  
**[1:14:44]** having a props like that and let's  
**[1:14:46]** extract all of these values so title  
**[1:14:48]** subtitle  
**[1:14:51]** and Center like that great and now let's  
**[1:14:54]** add some class names to this so last  
**[1:14:57]** name  
**[1:14:59]** is going to be a conditional so if we  
**[1:15:01]** have a Boolean Center in that case we're  
**[1:15:03]** going to use text Dash Center otherwise  
**[1:15:05]** we're going to use text Dash start like  
**[1:15:07]** that  
**[1:15:08]** and inside open another div and give it  
**[1:15:11]** a class name  
**[1:15:12]** of text to excel font Dash bold  
**[1:15:17]** and give it a value of title like this  
**[1:15:20]** and below that another div with the  
**[1:15:22]** class name  
**[1:15:25]** on dash light backslash neutral Dash 500  
**[1:15:29]** and mt-2  
**[1:15:31]** and give it a value of subtitle  
**[1:15:34]** great you can now close heading and you  
**[1:15:36]** can go back into components models  
**[1:15:38]** register model right here and let's give  
**[1:15:41]** this heading some inputs so  
**[1:15:44]** title is going to be welcome to Airbnb  
**[1:15:48]** and subtitle is going to be create an  
**[1:15:51]** account  
**[1:15:53]** great so we have our title and we have  
**[1:15:55]** our subtitle you can also try and Center  
**[1:15:58]** it for example you can see how that  
**[1:16:00]** looks I prefer on this side right here  
**[1:16:03]** great and now we're going to write our  
**[1:16:06]** inputs where we will able to uh where we  
**[1:16:08]** will be able to put our email name and  
**[1:16:11]** password and other all the other fields  
**[1:16:13]** great so create an input right here and  
**[1:16:16]** you already know the drill we're gonna  
**[1:16:17]** get an error but for that all you have  
**[1:16:19]** to do is going to create another folder  
**[1:16:22]** uh inside  
**[1:16:24]** components folder called inputs so new  
**[1:16:26]** folder inputs and inside of that new  
**[1:16:29]** file input.psx  
**[1:16:32]** great let's name it input  
**[1:16:35]** and all we're going to return for now is  
**[1:16:37]** a div  
**[1:16:39]** and let's just mark it as use client so  
**[1:16:42]** we don't forget that all right and now  
**[1:16:45]** let's go back into our models register  
**[1:16:47]** model and let's import this newly  
**[1:16:49]** created input you can import it from uh  
**[1:16:52]** dot dot slash inputs slash input like  
**[1:16:55]** that and once you save the error should  
**[1:16:57]** go away just make sure you open the  
**[1:17:00]** register model again great and now let's  
**[1:17:04]** add some props to this input so  
**[1:17:07]** interface input props is going to be  
**[1:17:10]** equal to IB which is a type of string  
**[1:17:12]** label which is a type of string  
**[1:17:15]** type which is an optional string  
**[1:17:18]** disable it is an optional string as well  
**[1:17:21]** pardon it's an optional Boolean  
**[1:17:24]** format price which is an optional  
**[1:17:27]** Boolean as well which we're going to use  
**[1:17:28]** when we are displaying prices in our  
**[1:17:30]** inputs required which is an optional  
**[1:17:32]** Boolean  
**[1:17:34]** and we're going to have a field called  
**[1:17:36]** register  
**[1:17:37]** don't confuse this with the action of  
**[1:17:40]** registering and creating a user no  
**[1:17:41]** register is a field which we're going to  
**[1:17:44]** need for react hook form so we're gonna  
**[1:17:47]** need this in our forms and it's going to  
**[1:17:49]** be a type of use form register  
**[1:17:52]** which you can import from react hook  
**[1:17:54]** form right here  
**[1:17:56]** and you can open the pointy brackets and  
**[1:17:59]** write field values inside which you can  
**[1:18:02]** also import from a react hook form like  
**[1:18:05]** that and it's going to be required and  
**[1:18:07]** then you're going to have errors which  
**[1:18:09]** is a type of field errors which you can  
**[1:18:11]** also import from react hook form so I'm  
**[1:18:14]** just going to collapse this so we can  
**[1:18:16]** nicely see what we're working with great  
**[1:18:19]** and now that we have this input procs  
**[1:18:22]** let's assign them here so react.fc into  
**[1:18:25]** the props  
**[1:18:26]** and let's extract all of them here so  
**[1:18:29]** we're going to have an ID we're going to  
**[1:18:30]** have a label we're going to have a type  
**[1:18:32]** which is a default of text  
**[1:18:35]** we're gonna have the disabled option  
**[1:18:37]** you're going to have format price we're  
**[1:18:39]** going to have register we're going to  
**[1:18:41]** have required we're gonna have errors  
**[1:18:45]** like that great  
**[1:18:47]** and now let's go ahead and let's style  
**[1:18:50]** our components a bit so in this div  
**[1:18:53]** I'm going to give it a class name  
**[1:18:57]** of w Dash pool relative like that and  
**[1:19:01]** first thing I'm going to do is I'm going  
**[1:19:02]** to create a format price conditional so  
**[1:19:05]** format price and end and all it's going  
**[1:19:08]** to do is going to render an icon bi  
**[1:19:11]** dollar  
**[1:19:12]** you can import bi dollar from react Dash  
**[1:19:15]** icons bi which I'm going to do now so  
**[1:19:17]** import  
**[1:19:18]** bi dollar from react Dash icon slash VI  
**[1:19:22]** like that  
**[1:19:23]** all right if we have a bi dollar we're  
**[1:19:25]** gonna give it a size of 24 and we're  
**[1:19:27]** going to give it a class name  
**[1:19:30]** of text Dash neutral Dash 700 absolute  
**[1:19:34]** position top Dash 5 and left Dash two  
**[1:19:39]** all right  
**[1:19:40]** and now let's actually write our input  
**[1:19:43]** element here  
**[1:19:45]** so you can hide this for now we're gonna  
**[1:19:47]** of course fill all of that so ID is  
**[1:19:50]** equal to ID disabled is equal to  
**[1:19:53]** disabled and now we're gonna open curly  
**[1:19:57]** brackets like this and we are going to  
**[1:19:59]** spread register function which we have  
**[1:20:02]** passed  
**[1:20:03]** and we're going to pass the ID as the  
**[1:20:04]** first parameter and then we're going to  
**[1:20:06]** pass the required option inside of the  
**[1:20:09]** second parameter which is an object  
**[1:20:11]** great and now below that we're going to  
**[1:20:14]** add a placeholder this is important it  
**[1:20:17]** needs to be an empty space so not just  
**[1:20:19]** this it needs to be an empty space the  
**[1:20:23]** reason we are doing that is because  
**[1:20:24]** we're going to do a trick uh where our  
**[1:20:27]** label and input are going to have a nice  
**[1:20:30]** floating animation so I just refreshed  
**[1:20:32]** so make sure that you have this okay so  
**[1:20:34]** we're getting an error for register let  
**[1:20:36]** me just fix that real quick the error is  
**[1:20:39]** coming is because we have not passed  
**[1:20:41]** anything in this input right here so  
**[1:20:43]** let's go ahead and do that because we  
**[1:20:45]** actually can because we have the  
**[1:20:47]** register field right here so  
**[1:20:49]** you can go ahead and you can edit some  
**[1:20:52]** values so let's give it an ID of email  
**[1:20:54]** let's give it a label of email with a  
**[1:20:57]** capital E disabled is going to be is  
**[1:21:00]** loading  
**[1:21:02]** register is going to be register  
**[1:21:05]** errors is going to be errors and we're  
**[1:21:08]** going to manually write required like  
**[1:21:10]** that and if you refresh and going to  
**[1:21:12]** sign up again the error is gone but we  
**[1:21:15]** are still not seeing our input so for  
**[1:21:17]** that let's go back into our inputs input  
**[1:21:19]** right here and let's finally style this  
**[1:21:23]** so after placeholder add a type which is  
**[1:21:26]** type and now let's write the conditional  
**[1:21:28]** class names so open class name open  
**[1:21:30]** curly brackets write template literals  
**[1:21:33]** here  
**[1:21:34]** and let's write some static ones first  
**[1:21:36]** so it's going to be a peer class so we  
**[1:21:39]** can control our sibling you're going to  
**[1:21:40]** see that in a second W Dash full b-4  
**[1:21:44]** pp-6  
**[1:21:47]** font dash light  
**[1:21:49]** BG Dash White  
**[1:21:53]** order Dash 2 rounded Dash MD  
**[1:21:58]** outline Dash none  
**[1:22:01]** transition  
**[1:22:03]** disable opacity 70 disable cursor not  
**[1:22:10]** allowed  
**[1:22:12]** now we're going to add a conditional  
**[1:22:15]** format price so if we have a formal  
**[1:22:17]** price option we're going to add a  
**[1:22:19]** padding last nine otherwise default is  
**[1:22:22]** going to be heading left 4.  
**[1:22:25]** now we're going to add an option if we  
**[1:22:27]** have an error so errors  
**[1:22:28]** ID like that so if in the errors object  
**[1:22:31]** we can find the ID of this input in that  
**[1:22:34]** case we're going to change the border to  
**[1:22:37]** rows 500 which is an error color  
**[1:22:39]** otherwise it's going to be border Dash  
**[1:22:41]** neutral 300 like that and you can copy  
**[1:22:44]** and paste this one more time and we're  
**[1:22:46]** gonna change this one  
**[1:22:48]** to also cover the focus as well so Focus  
**[1:22:51]** border Rose 500 and otherwise it's going  
**[1:22:54]** to be Focus border and it's not going to  
**[1:22:57]** be neutral 300 it's going to be black  
**[1:22:59]** like that so if there is an error it's  
**[1:23:02]** going to be Focus border Rose 500  
**[1:23:04]** otherwise it's going to be Focus modern  
**[1:23:06]** black and as you can see we have our  
**[1:23:08]** input right here great job all right and  
**[1:23:12]** now let's add a label here which is  
**[1:23:14]** gonna nicely animate to the top you're  
**[1:23:17]** gonna see how cool that effect looks  
**[1:23:19]** like all right  
**[1:23:21]** uh so just below this press enter and  
**[1:23:24]** let's write label element  
**[1:23:29]** inside you can just put label like this  
**[1:23:31]** right now it's here at the bottom but  
**[1:23:34]** we're gonna style that to make it look  
**[1:23:35]** better so open class name  
**[1:23:37]** conditional open template literal  
**[1:23:39]** strings  
**[1:23:41]** and inside of that you're going to write  
**[1:23:43]** absolute  
**[1:23:44]** tax Dash ND duration  
**[1:23:48]** 150 milliseconds transformed  
**[1:23:51]** minus Translate  
**[1:23:54]** minus y minus 3 like that  
**[1:23:57]** you can see it's moving all around but  
**[1:23:59]** don't worry we're gonna fixate it top  
**[1:24:01]** Dash five  
**[1:24:02]** z-10  
**[1:24:05]** origin Dash square brackets zero  
**[1:24:09]** we're going to add a conditional format  
**[1:24:11]** price  
**[1:24:12]** left-9  
**[1:24:14]** otherwise left 4  
**[1:24:17]** you can already see it starting to get  
**[1:24:19]** in its position  
**[1:24:21]** now  
**[1:24:23]** I'm going to remind you we added this  
**[1:24:24]** peer class to our input that means that  
**[1:24:27]** we can control what happens to the label  
**[1:24:29]** on the various actions that happen in  
**[1:24:32]** the input field so that's what I'm going  
**[1:24:34]** to do here I'm going to write peer Dash  
**[1:24:36]** placeholder  
**[1:24:38]** Dash shown  
**[1:24:40]** hail Dash 100 so it's a long command but  
**[1:24:43]** that's what we're going to do and then  
**[1:24:45]** below that here Dash placeholder Dash  
**[1:24:49]** shown again and I made a mistake so  
**[1:24:52]** placeholder like that it's gonna have  
**[1:24:55]** translate Dash Y dash zero  
**[1:24:58]** like that  
**[1:25:00]** so now you can see that when I click  
**[1:25:02]** well nothing is yet happening but just  
**[1:25:03]** wait a second here Dash Focus so when I  
**[1:25:07]** focus on input we're going to scale it  
**[1:25:09]** to 75 percent and when I focus on input  
**[1:25:12]** it's also going to minus translate minus  
**[1:25:16]** y minus 4. and now you can see what a  
**[1:25:20]** cool effect this actually is when we  
**[1:25:23]** click we can see how it hovers above our  
**[1:25:27]** text great and we're also going to add  
**[1:25:29]** an option for error so errors  
**[1:25:32]** if we can find an error by this ID text  
**[1:25:35]** is going to be rows 500 otherwise the  
**[1:25:38]** text is going to be sync  
**[1:25:40]** 100. great  
**[1:25:43]** so you can see that we can now write and  
**[1:25:47]** see how nice this looks  
**[1:25:49]** great job  
**[1:25:50]** uh you have successfully finished the  
**[1:25:53]** entire input good job and now let's go  
**[1:25:56]** back in the register model right here  
**[1:25:58]** and let's add some other fields it's  
**[1:26:00]** going to have an input field sorry an  
**[1:26:02]** email field but it's going to have two  
**[1:26:04]** more Fields here so the second one is  
**[1:26:06]** going to be name so give it an ID of  
**[1:26:08]** name and a label of name as well and  
**[1:26:11]** last one is going to be password make  
**[1:26:13]** sure you give it a type of password as  
**[1:26:15]** well  
**[1:26:16]** and the label is going to be password  
**[1:26:19]** like that  
**[1:26:21]** and you can actually try and click  
**[1:26:22]** continue and you can see how our  
**[1:26:24]** validation is working why is it working  
**[1:26:27]** so easy like that well because on submit  
**[1:26:29]** we wrapped our on submit function with  
**[1:26:31]** this hook uh handle submit like that so  
**[1:26:35]** great it's not going to allow us to  
**[1:26:37]** submit anything if we have not  
**[1:26:40]** field all of the fillets so I'm going to  
**[1:26:42]** fill the fields now and what's happened  
**[1:26:44]** well we probably got an error I mean we  
**[1:26:46]** definitely got an error because this  
**[1:26:48]** axios post does not exist so I'm gonna  
**[1:26:50]** actually open my console a little bit  
**[1:26:53]** and you can see when I click continue  
**[1:26:54]** I'm getting an axis error because this  
**[1:26:57]** does not exist yet so all I want to do  
**[1:26:59]** now is I want to replace this console  
**[1:27:02]** log with a toaster so in order to do  
**[1:27:05]** that let's open our terminal one more  
**[1:27:06]** time  
**[1:27:08]** and let's shut down the app and write  
**[1:27:10]** npm install react hot post  
**[1:27:17]** great and now run npm run Dev again and  
**[1:27:21]** make sure you refresh  
**[1:27:25]** all right so I'm gonna open this up one  
**[1:27:28]** more time we can close the terminal now  
**[1:27:31]** and I want you to create a new folder  
**[1:27:34]** inside this app folder called providers  
**[1:27:37]** so providers like this and inside of  
**[1:27:40]** that create a new file toaster provider  
**[1:27:45]** dot TSX like that great well you want to  
**[1:27:49]** mark it as use client  
**[1:27:53]** and you want to import  
**[1:27:55]** poster from react Dash code dash toast  
**[1:28:00]** like that and all you want to do is  
**[1:28:02]** return poster provider like this  
**[1:28:06]** it's going to return  
**[1:28:08]** a toaster which is a self-closing tag  
**[1:28:11]** and expert default  
**[1:28:16]** toaster provider so why am I doing this  
**[1:28:19]** what the need for it why did I not just  
**[1:28:21]** use this wherever I need to use it well  
**[1:28:23]** this is the problem with well not a  
**[1:28:25]** problem but we have to change our way of  
**[1:28:27]** thinking toaster is a foreign Library  
**[1:28:30]** which means it's not adjusted the next  
**[1:28:32]** 13 app router here so it is a client  
**[1:28:35]** this is a client component which we want  
**[1:28:38]** to use inside our app so the way we do  
**[1:28:41]** that not always but especially when  
**[1:28:43]** we're using this npm packages like this  
**[1:28:45]** we have to create a little provider or a  
**[1:28:47]** wrapper around it so it needs to have at  
**[1:28:50]** least one client parent right and now we  
**[1:28:54]** can use this toaster provider in our  
**[1:28:57]** layout.dsx right here so you can  
**[1:28:59]** actually go into client only here and  
**[1:29:01]** you can feel free to add toaster  
**[1:29:04]** provider like this  
**[1:29:06]** and you can import it from dot slash  
**[1:29:08]** providers toaster provider you can try  
**[1:29:11]** and use toaster like that but you're  
**[1:29:13]** gonna get an error you might get an  
**[1:29:15]** error actually yeah because we are  
**[1:29:18]** importing a component that needs use  
**[1:29:19]** effect and it requires at least one  
**[1:29:21]** parent which is a client so make sure  
**[1:29:24]** you import toaster provider which we  
**[1:29:26]** just created that is the reason why we  
**[1:29:28]** did that so just to wrap it up in our  
**[1:29:31]** client only we now have hosted provider  
**[1:29:33]** register model and navbar and now that  
**[1:29:35]** we have the toaster provider here we can  
**[1:29:37]** actually replace our failure message  
**[1:29:40]** here so I'm gonna go back into my  
**[1:29:42]** register model  
**[1:29:47]** and I'm going to write instead of  
**[1:29:49]** console log I'm gonna write  
**[1:29:52]** post which I can import from react hot  
**[1:29:55]** toast uh right here react hot toast  
**[1:29:59]** toast that error and I'm just going to  
**[1:30:02]** pass error like that  
**[1:30:05]** so if I try now  
**[1:30:08]** oh made a mistake so we cannot use this  
**[1:30:10]** error I'm just gonna write something  
**[1:30:12]** went  
**[1:30:16]** wrong like that  
**[1:30:19]** just refresh going to sign up let's try  
**[1:30:23]** again and you can see something went  
**[1:30:25]** wrong great  
**[1:30:28]** and I'm just going to change the  
**[1:30:29]** capitalization  
**[1:30:31]** Perfect all right  
**[1:30:33]** and now what I want to do is I want to  
**[1:30:35]** add uh placeholders for our social  
**[1:30:38]** signing so Google and GitHub right so  
**[1:30:41]** let's go ahead and let's create just the  
**[1:30:44]** way we did with this body content we're  
**[1:30:46]** going to create footer content now so  
**[1:30:49]** const footer content  
**[1:30:54]** is gonna have a div  
**[1:30:56]** and give it a class name of Plex Flex  
**[1:30:58]** slash call yeah four and sorry gap-4  
**[1:31:02]** empty  
**[1:31:03]** Dash three  
**[1:31:05]** and let's just place it right here so  
**[1:31:07]** footer footer content  
**[1:31:09]** so we can see what we are doing  
**[1:31:13]** so let's start by giving an HR element  
**[1:31:15]** right here  
**[1:31:17]** and now let's write button  
**[1:31:20]** which it can be self-closing like this  
**[1:31:23]** let's give it an option of outline oh my  
**[1:31:26]** bad we have to import the button  
**[1:31:28]** so make sure you import button from dot  
**[1:31:30]** dot slash button in the register model  
**[1:31:33]** give it an option of outline  
**[1:31:36]** give it a label  
**[1:31:38]** continue with Google  
**[1:31:41]** give it an icon  
**[1:31:42]** FC Google and we can import FC Google  
**[1:31:46]** forever actually imported at the  
**[1:31:48]** beginning so we have react icon slash FC  
**[1:31:50]** for FC Google right here  
**[1:31:52]** great and it's missing an on click  
**[1:31:54]** function  
**[1:31:56]** so let's just give it an empty function  
**[1:31:58]** like that  
**[1:32:00]** and the reason we are not seeing  
**[1:32:01]** anything is because I have not added the  
**[1:32:04]** footer in our model so let's go back  
**[1:32:06]** into components models model right here  
**[1:32:08]** you can see I have this footer that is  
**[1:32:10]** not used anywhere  
**[1:32:13]** so let's go down to the bottom right  
**[1:32:14]** here  
**[1:32:16]** and just below this div which wraps our  
**[1:32:18]** buttons let's add a footer like this  
**[1:32:23]** and now if you save you can see that we  
**[1:32:26]** have this continue with Google which we  
**[1:32:28]** added in our register model so just to  
**[1:32:31]** repeat  
**[1:32:32]** your model that TSX needs to use this  
**[1:32:34]** footer prop which is just below this div  
**[1:32:37]** which handles the two buttons like that  
**[1:32:40]** I forgot to put it so just make sure  
**[1:32:43]** that none of the props you passed is  
**[1:32:45]** unused here all right now we can go back  
**[1:32:48]** into register model and let's continue  
**[1:32:49]** working  
**[1:32:51]** on the GitHub icon as well so you can  
**[1:32:55]** just copy and paste this right here  
**[1:32:58]** and this one is going to be continue  
**[1:33:00]** with git shot  
**[1:33:02]** and it's going to use AI build hit sub  
**[1:33:05]** option  
**[1:33:07]** great so now we have those two options  
**[1:33:09]** and one last thing that I want to do is  
**[1:33:12]** add another div  
**[1:33:13]** it's going to have a class name  
**[1:33:17]** of text Dash neutral  
**[1:33:20]** Dash 500 tax Dash is Center mt-4 and  
**[1:33:25]** font light  
**[1:33:26]** and inside of that  
**[1:33:29]** we're gonna create uh a div  
**[1:33:33]** which is going to ask already have an  
**[1:33:37]** account  
**[1:33:39]** make sure you wrap that in a div as well  
**[1:33:45]** like that  
**[1:33:48]** and just copy and paste  
**[1:33:51]** and the second is going to say log in  
**[1:33:53]** like that and let's just give it a class  
**[1:33:56]** name  
**[1:33:57]** of flex Black slash row items touch  
**[1:34:00]** Center and GAP Dash 2 like that  
**[1:34:02]** and you can see we now have this uh  
**[1:34:05]** question right here  
**[1:34:07]** and I want to give this login a class  
**[1:34:09]** name so it looks a bit different  
**[1:34:12]** paper  
**[1:34:14]** so text Dash neutral Dash 800  
**[1:34:19]** cursor Dash pointer  
**[1:34:24]** and hover underlined  
**[1:34:27]** and let's also give this text Dash  
**[1:34:30]** Center option as well  
**[1:34:32]** uh let's actually try with justify  
**[1:34:35]** Center  
**[1:34:37]** great so I'm just going to collapse this  
**[1:34:40]** so you can see what I'm writing great so  
**[1:34:42]** the main div is going to have justify  
**[1:34:43]** Dash Center Flex flat throw item Center  
**[1:34:46]** Gap to great and all this is going to do  
**[1:34:49]** for now  
**[1:34:50]** is going to close the model so we're  
**[1:34:53]** going to use register model  
**[1:34:55]** on close like that  
**[1:34:58]** so if we click on login because we don't  
**[1:35:00]** have the uh model yet it's just going to  
**[1:35:03]** close it great good job you finish the  
**[1:35:06]** UI for register in the next part we are  
**[1:35:08]** actually going to create our Prisma our  
**[1:35:10]** models our mongodb database and we're  
**[1:35:13]** gonna make this completely functional  
**[1:35:15]** because we're also going to create this  
**[1:35:16]** API slash register route good job  
**[1:35:21]** so in this part of the tutorial we're  
**[1:35:23]** going to add functionality to our  
**[1:35:25]** register model and we will enable  
**[1:35:27]** creation of the user in order to do that  
**[1:35:29]** we need to set up our Prisma and mongodb  
**[1:35:31]** so let's head into our terminal right  
**[1:35:34]** here and I'm going to shut down the  
**[1:35:35]** application for now and I'm going to run  
**[1:35:38]** the following command npm install Dash D  
**[1:35:41]** Prisma  
**[1:35:43]** after Prisma has been installed we can  
**[1:35:46]** run the following command MPX Prisma  
**[1:35:49]** init and press enter  
**[1:35:54]** MTX Prisma in it has created a couple of  
**[1:35:56]** files in our repository so let's take a  
**[1:35:58]** look at them I'm going to collapse  
**[1:35:59]** everything here and we have a new folder  
**[1:36:02]** called Prisma right here and inside of  
**[1:36:04]** that we have schema.risma  
**[1:36:07]** it is set up to use postgra SQL we're  
**[1:36:11]** going to change that and we also have  
**[1:36:13]** another file right here dot environment  
**[1:36:15]** which has been filled with the  
**[1:36:17]** postgresql  
**[1:36:19]** placeholder URL so we're going to change  
**[1:36:21]** both of that because we're going to use  
**[1:36:23]** mongodb so first things first let's go  
**[1:36:26]** into Prisma folder schema.prisma and  
**[1:36:29]** let's replace postgresql with mongodb  
**[1:36:32]** like that  
**[1:36:34]** now the second thing we have to do is we  
**[1:36:36]** have to add the proper database URL that  
**[1:36:38]** we can fill our environment file with in  
**[1:36:42]** order to do that let's head into Google  
**[1:36:43]** and let's search mongodb Atlas and let's  
**[1:36:47]** select the first URL  
**[1:36:52]** click on sign in and depending on  
**[1:36:55]** whether you're logged in or not you  
**[1:36:57]** might have to create an account I'm  
**[1:36:58]** going to use Google login I already have  
**[1:37:01]** an account for this great you should be  
**[1:37:03]** greeted with a similar page like this  
**[1:37:05]** and you should find the button which  
**[1:37:07]** says build a database in your case it  
**[1:37:09]** might be in the upper right corner in my  
**[1:37:11]** case it's right here  
**[1:37:15]** now just make sure you select the free  
**[1:37:18]** option right here for me it's the last  
**[1:37:20]** option here and it says free right here  
**[1:37:22]** and free here on the bottom as well  
**[1:37:25]** provider does not matter as well as the  
**[1:37:27]** region and the name can stay the same  
**[1:37:29]** cluster zero so just confirm that you're  
**[1:37:31]** using the free database here and free  
**[1:37:33]** right here and just click create  
**[1:37:38]** great now you have to create your user I  
**[1:37:41]** highly suggest you use something very  
**[1:37:43]** very simple for this tutorial for  
**[1:37:45]** example my username is going to be  
**[1:37:47]** Antonio I'm going to zoom in a bit so  
**[1:37:49]** you can see and my password is also  
**[1:37:51]** going to be Antonio if you're creating a  
**[1:37:53]** secure password just make sure it does  
**[1:37:55]** not have any special characters in it  
**[1:37:57]** especially spaces uh question marks and  
**[1:38:00]** stuff like that because that can cause  
**[1:38:01]** problems and after you selected your  
**[1:38:03]** username and your password just click  
**[1:38:06]** create user great after your user has  
**[1:38:09]** been created uh you should add your IP  
**[1:38:12]** address to the list but in my experience  
**[1:38:14]** a lot of people have problems with this  
**[1:38:16]** because they have a dynamic IP address  
**[1:38:18]** which means that sometimes it can happen  
**[1:38:20]** that you cannot connect to your mongodb  
**[1:38:23]** and you get a topology error in order to  
**[1:38:25]** fix that I highly suggest you add the  
**[1:38:27]** following IP address to your list of IP  
**[1:38:29]** addresses  
**[1:38:31]** 0.0.0.0 slash zero  
**[1:38:34]** like this  
**[1:38:36]** and just press add entry  
**[1:38:38]** this is going to allow any IP address to  
**[1:38:41]** connect to your cluster so just make  
**[1:38:43]** sure you don't share the URL where it's  
**[1:38:45]** not needed great and you can press  
**[1:38:47]** finish and close and press go to  
**[1:38:49]** databases right here  
**[1:38:54]** great you should see your cluster right  
**[1:38:56]** here and press on the connect button  
**[1:38:58]** here  
**[1:39:00]** and select Connect using vs code we're  
**[1:39:03]** not actually going to be using vs code  
**[1:39:04]** to connect but it gives us the type of  
**[1:39:07]** URL that is compatible with Prisma so  
**[1:39:10]** just copy this URL right here and now  
**[1:39:13]** let's go back into our environment file  
**[1:39:15]** here and I'm going to replace this  
**[1:39:17]** database URL entirely and remove it I'm  
**[1:39:20]** just going to leave the strings for now  
**[1:39:21]** and I'm going to paste this new URL that  
**[1:39:24]** we copied from here  
**[1:39:26]** and what we have to do here is we have  
**[1:39:28]** to replace this password with my actual  
**[1:39:31]** password and if you remember a few  
**[1:39:33]** moments ago I used a simple combination  
**[1:39:35]** of Antonio and Antonio so I'm going to  
**[1:39:37]** replace my password with Antonio like  
**[1:39:40]** this and just make sure at the end you  
**[1:39:43]** have a slash test or slash whatever your  
**[1:39:45]** database Name Is by default it is going  
**[1:39:47]** to be test so you can just leave it like  
**[1:39:49]** this but important to notice if you  
**[1:39:51]** don't have this at the end Prisma is not  
**[1:39:53]** going to work  
**[1:39:54]** great you successfully have the  
**[1:39:57]** environment and now you can head back  
**[1:39:58]** into schema.prisma right here  
**[1:40:01]** and one thing I want you to notice if  
**[1:40:03]** you're not seeing this nice syntax like  
**[1:40:06]** I am for example my generator and client  
**[1:40:08]** is blue color and I can clearly distinct  
**[1:40:10]** what is a string what is a constant what  
**[1:40:13]** is a function if you are seeing  
**[1:40:15]** everything in a plain white text it  
**[1:40:17]** means you're missing an extension so  
**[1:40:19]** just go into your extension Marketplace  
**[1:40:21]** and type in Prisma  
**[1:40:23]** and you're gonna see the first right  
**[1:40:25]** here I already have that so just make  
**[1:40:27]** sure you install that so you have some  
**[1:40:29]** nice syntax highlighting and formatting  
**[1:40:31]** great now let's head back into our  
**[1:40:33]** schema.prisma and let's create all of  
**[1:40:36]** our models here so first model we're  
**[1:40:38]** gonna have to create is the user model  
**[1:40:40]** so go ahead and write model user let's  
**[1:40:44]** give it an ID which is a type of string  
**[1:40:46]** now because we are working with mongodb  
**[1:40:49]** we have to map this ID to object ID  
**[1:40:51]** which is a specific type that mongodb  
**[1:40:54]** uses so go ahead and write the following  
**[1:40:57]** at ID at default in parenthesis write  
**[1:41:01]** Auto and execute the outer function and  
**[1:41:05]** then you're going to write add map open  
**[1:41:07]** parenthesis open annotations underscore  
**[1:41:10]** ID and Lasting at db.object ID like that  
**[1:41:15]** every model in our database is going to  
**[1:41:17]** need to have this type of ID we're only  
**[1:41:20]** going to write it once and we're going  
**[1:41:21]** to copy it for the other ones great now  
**[1:41:24]** our user also is going to need to have  
**[1:41:26]** an email which is a type of string which  
**[1:41:28]** is optional you can see that it's  
**[1:41:29]** optional because we put a question mark  
**[1:41:31]** at the end  
**[1:41:33]** and also make sure that email is unique  
**[1:41:36]** in order to make it unique you need to  
**[1:41:38]** add an add sign unique like that great  
**[1:41:41]** and just above email I want to add name  
**[1:41:44]** which is also a string and optional like  
**[1:41:47]** that great now let's add email verified  
**[1:41:52]** that is going to be a date time and it's  
**[1:41:54]** optional as well  
**[1:41:56]** image is a string which is optional as  
**[1:41:59]** well hashed password is something we're  
**[1:42:02]** going to use for our credential  
**[1:42:04]** authentication so using name email and  
**[1:42:07]** password when we registered uh so that  
**[1:42:10]** is going to be an optional string as  
**[1:42:11]** well  
**[1:42:13]** then we have created add which is a date  
**[1:42:16]** time which uses at default and inside  
**[1:42:20]** the brackets right now and execute it  
**[1:42:22]** like that  
**[1:42:23]** and then we have the updated app which  
**[1:42:26]** is also a date time but they can use  
**[1:42:28]** this special object updated at  
**[1:42:32]** great  
**[1:42:33]** and now we have favorites IDs which is a  
**[1:42:37]** string of arrays sorry array of strings  
**[1:42:41]** we and that type of string is DB object  
**[1:42:44]** ID great so why are some of these fields  
**[1:42:48]** optional or because we are also going to  
**[1:42:50]** enable social login so we cannot set  
**[1:42:53]** hash password to be required for example  
**[1:42:55]** because hash password is not going to  
**[1:42:57]** exist if we log in using Google or  
**[1:42:59]** GitHub and favorite IDs to explain that  
**[1:43:02]** a little bit so we're going to push  
**[1:43:04]** array of IDs every time we favorite a  
**[1:43:07]** listing we're going to push their ID  
**[1:43:09]** here and that's how we are going to know  
**[1:43:11]** whether we have favorited or haven't  
**[1:43:13]** favored that a specific listing  
**[1:43:15]** now we have to create a couple of  
**[1:43:17]** relations to some other models which we  
**[1:43:19]** will use and first is accounts so a user  
**[1:43:23]** can have many accounts so for that you  
**[1:43:26]** just have to write account and accounts  
**[1:43:28]** right here  
**[1:43:30]** we have not created the account model  
**[1:43:32]** right here so we're gonna get an error  
**[1:43:34]** but we're going to fix that in a moment  
**[1:43:35]** another relation that user model is  
**[1:43:37]** going to have is listings so go ahead  
**[1:43:39]** and write listings and just write  
**[1:43:41]** listing an array at the end and the same  
**[1:43:44]** thing is going to be for reservations  
**[1:43:49]** so user is going to be able to have many  
**[1:43:51]** reservations great  
**[1:43:54]** now let's go ahead and let's create the  
**[1:43:56]** account model which is the first  
**[1:43:57]** relation we have here this account model  
**[1:44:00]** is going to be used for our social  
**[1:44:01]** logins so it needs to have this exact  
**[1:44:04]** Fields otherwise social login is not  
**[1:44:06]** going to work  
**[1:44:08]** so model account  
**[1:44:10]** which you can just copy and paste the ID  
**[1:44:12]** which we used in user right here  
**[1:44:18]** and then you're gonna need user ID  
**[1:44:22]** so user ID which is a string DB object  
**[1:44:26]** ID  
**[1:44:28]** side with the string  
**[1:44:30]** provider which is a string  
**[1:44:36]** provider account ID which is also a  
**[1:44:39]** string refresh underscore token which is  
**[1:44:42]** an optional string and a type of DB dot  
**[1:44:45]** string  
**[1:44:48]** access  
**[1:44:50]** underscore token which is also an  
**[1:44:52]** optional string VB dot string like that  
**[1:44:56]** expires underscore at which is an  
**[1:45:00]** optional integer  
**[1:45:03]** token underscore type which is an  
**[1:45:06]** optional string  
**[1:45:08]** slope which is an optional string ID  
**[1:45:11]** underscore token which is an optional  
**[1:45:14]** string  
**[1:45:15]** with DB that string at the end  
**[1:45:19]** and session underscore state which is an  
**[1:45:23]** optional string  
**[1:45:25]** and now we just have to complete the  
**[1:45:27]** relation between the user here so let's  
**[1:45:29]** go ahead and write user in user at  
**[1:45:32]** relation  
**[1:45:34]** builds open an array and write user ID  
**[1:45:39]** comma references ID and on delete  
**[1:45:43]** Cascade like that so what this line does  
**[1:45:47]** exactly is it creates a relation with  
**[1:45:50]** the user using the field user ID right  
**[1:45:53]** here and it references to the user model  
**[1:45:56]** ID field right here so we're going to  
**[1:45:59]** store this ID in this user ID field  
**[1:46:02]** right here and on the lead we are giving  
**[1:46:05]** it an instruction what happens to this  
**[1:46:08]** record once user is deleted for example  
**[1:46:11]** great  
**[1:46:13]** uh before we move on I still need a  
**[1:46:16]** couple of things in this account model  
**[1:46:18]** so you're gonna write add at unique  
**[1:46:22]** and inside of that you're going to write  
**[1:46:24]** provider and provider account ID so we  
**[1:46:28]** need a unique combination of these two  
**[1:46:30]** Fields right here that is different than  
**[1:46:33]** individually writing ad unique like this  
**[1:46:35]** so using this unique we need a unique  
**[1:46:37]** combination of the two great now let's  
**[1:46:41]** create our listing model which is next  
**[1:46:43]** so let's go ahead and write model  
**[1:46:45]** listing  
**[1:46:47]** and first things first let's just copy  
**[1:46:49]** the ID either from account or user model  
**[1:46:53]** great next thing the listing is going to  
**[1:46:56]** have is the required title which is a  
**[1:46:58]** type of string description which is also  
**[1:47:01]** required in a type of string image  
**[1:47:03]** source which is also required and a type  
**[1:47:05]** of string which is going to aim at  
**[1:47:07]** cloudinary CDN you're going to see that  
**[1:47:09]** in the future then we need created at  
**[1:47:12]** which is a date time let's use this at  
**[1:47:15]** default and now inside of the  
**[1:47:17]** parenthesis category  
**[1:47:20]** which is a type of string  
**[1:47:23]** room count which is a type of integer  
**[1:47:26]** bathroom count which is a type of  
**[1:47:28]** integer as well  
**[1:47:30]** guest count which is a type of integer  
**[1:47:33]** as well and location value which is a  
**[1:47:36]** type of string now it's gonna have a  
**[1:47:38]** user relations obviously we also need  
**[1:47:41]** user ID which is a type of string but  
**[1:47:44]** type of DB object ID as well  
**[1:47:47]** and price which is a type of integer and  
**[1:47:50]** just like we did with account we need to  
**[1:47:53]** create a relation with the user one more  
**[1:47:55]** time so let's go ahead and write user  
**[1:47:57]** user add relation  
**[1:48:00]** builds user ID  
**[1:48:03]** references ID on the lead Cascade  
**[1:48:08]** so exactly the same as we did with  
**[1:48:11]** account again this user ID field right  
**[1:48:14]** here will reference  
**[1:48:16]** the user model ID field right here great  
**[1:48:19]** and every listing is also going to have  
**[1:48:22]** an array of reservations so let's go  
**[1:48:25]** ahead and write reservations reservation  
**[1:48:28]** like that  
**[1:48:30]** and last field we have to create  
**[1:48:32]** my apologies last Model we have to  
**[1:48:34]** create is the reservation model so let's  
**[1:48:36]** go ahead and write model reservation  
**[1:48:40]** and inside of that let's give it an ID  
**[1:48:43]** first which you can copy again either  
**[1:48:45]** from listing account or user they're all  
**[1:48:47]** exactly the same  
**[1:48:50]** and next thing write user ID screen DB  
**[1:48:54]** object ID  
**[1:48:56]** listing ID string DB object ID also  
**[1:49:02]** start  
**[1:49:03]** date which is a date time end date which  
**[1:49:07]** is a date time  
**[1:49:09]** total price which is an integer and  
**[1:49:13]** created at  
**[1:49:15]** which is a date time that defaults  
**[1:49:18]** now  
**[1:49:20]** and now we have to finish these  
**[1:49:22]** relations here so user user relation  
**[1:49:28]** builds user ID references ID on delete  
**[1:49:35]** Cascade  
**[1:49:36]** but it's also going to need to have a  
**[1:49:38]** listing relation so write listing  
**[1:49:40]** listing at relation  
**[1:49:43]** Fields listing ID  
**[1:49:47]** references ID on the lead  
**[1:49:51]** Cascade so you've already seen the user  
**[1:49:54]** explanation but the listing explanation  
**[1:49:56]** is exactly the same so we will be using  
**[1:49:58]** the listing ID field in order to  
**[1:50:00]** reference to an ID field in the listing  
**[1:50:03]** model right here great and that's it for  
**[1:50:06]** our Prisma schema what we can do next is  
**[1:50:10]** we can actually push this to our  
**[1:50:12]** database so right now if you click on  
**[1:50:14]** browse collections in your mongodb  
**[1:50:17]** you're not going to see anything right  
**[1:50:19]** so we're going to run a command now  
**[1:50:21]** which is going to enable us to push this  
**[1:50:24]** to the database so let's go into our  
**[1:50:26]** terminal  
**[1:50:28]** and before you do this just make sure  
**[1:50:30]** you added your database URL right here  
**[1:50:33]** otherwise it won't be able to connect  
**[1:50:35]** so let's go ahead and write MPX Prisma  
**[1:50:38]** DB push  
**[1:50:45]** and you can see that it's playing the  
**[1:50:47]** following changes our user account  
**[1:50:49]** listing and reservation collections  
**[1:50:51]** which we have created great  
**[1:50:54]** great and when you run pre npx Prisma DB  
**[1:50:57]** push for the first time you will also be  
**[1:50:59]** running this running generate function  
**[1:51:01]** for me it took a bit longer around three  
**[1:51:03]** minutes for you it might be instant  
**[1:51:04]** depending on your network connectivity  
**[1:51:07]** great  
**[1:51:09]** and now if you go back to your cluster  
**[1:51:10]** and click refresh  
**[1:51:12]** you should be able to see all the new  
**[1:51:14]** collections so we have account  
**[1:51:15]** collection listing collection  
**[1:51:17]** reservation and user collection great  
**[1:51:19]** and now we have to install some packages  
**[1:51:22]** which we will use for next out so I have  
**[1:51:26]** the next out documentation here and  
**[1:51:28]** these are the packages we are going to  
**[1:51:30]** install  
**[1:51:31]** so let's clear the terminal and let's  
**[1:51:33]** write npm install next dash out at  
**[1:51:37]** Prisma slash client and at next dash out  
**[1:51:41]** slash Prisma Dash adapter so next out at  
**[1:51:47]** Prisma slash client let me just expand  
**[1:51:50]** this a little bit  
**[1:51:52]** like this so these are the three  
**[1:51:54]** packages uh which we are going to need  
**[1:51:56]** next out prisoner client and next out  
**[1:51:58]** slash Prisma adapter  
**[1:52:01]** all right  
**[1:52:05]** and just press enter to install those  
**[1:52:08]** great and we're also going to need  
**[1:52:10]** another package for our personal use for  
**[1:52:12]** credential login and that is Big Crypt  
**[1:52:14]** so go ahead and run npm install bigcrypt  
**[1:52:23]** and since bigcrypt does not come with  
**[1:52:26]** types by default you'll also need to  
**[1:52:28]** install npm install Dash D add types  
**[1:52:31]** slash vcrypt  
**[1:52:35]** great and before we move on  
**[1:52:38]** let's create our Prisma DB util cell in  
**[1:52:42]** order to do that let's go and close  
**[1:52:45]** everything go into app and create a new  
**[1:52:48]** folder called Libs  
**[1:52:50]** and inside of that create a new file  
**[1:52:52]** Prisma db.ds like that  
**[1:52:56]** and inside I'm going to import  
**[1:52:58]** Prisma  
**[1:53:00]** client from add slash Prisma client like  
**[1:53:03]** that and first let's write some types  
**[1:53:06]** for this Prisma so declare  
**[1:53:08]** Global open curly brackets VAR Prisma  
**[1:53:13]** Prisma client  
**[1:53:16]** pipe undefined  
**[1:53:19]** great and now just write const client is  
**[1:53:23]** equal to Global this dot Prisma at at  
**[1:53:27]** sorry pipe pipe new Prisma client  
**[1:53:32]** and then just write if  
**[1:53:35]** process.environment dot node environment  
**[1:53:38]** is not equal to production sorry  
**[1:53:41]** production like this  
**[1:53:43]** Global this dot Prisma is equal to  
**[1:53:47]** client  
**[1:53:49]** and just export the default client at  
**[1:53:52]** the end like this  
**[1:53:54]** so we import Prisma client and we give a  
**[1:53:57]** global definition of Prisma so it can  
**[1:54:00]** work throughout our code then we create  
**[1:54:02]** a constant called client which either  
**[1:54:05]** searches for  
**[1:54:06]** globaldists.prisma or it creates a new  
**[1:54:08]** Prisma client and then we create an if  
**[1:54:11]** clause which checks if we are in  
**[1:54:13]** development by checking if we are not in  
**[1:54:15]** production so if node environment is not  
**[1:54:18]** in production then we set the Prisma  
**[1:54:21]** client we set the  
**[1:54:24]** globaldis.prisma to this newly created  
**[1:54:26]** client right here so why did we write  
**[1:54:28]** this code well because next js13 hot  
**[1:54:31]** reloading can cause a bunch of this new  
**[1:54:34]** Prisma client instances to be created  
**[1:54:36]** giving us a warning in the terminal so  
**[1:54:39]** this way we assign the Prisma client to  
**[1:54:41]** a global this variable which is not  
**[1:54:44]** affected by hot reload so this is just a  
**[1:54:46]** best practice for using Prisma with next  
**[1:54:50]** 13. if you want to you could technically  
**[1:54:52]** import Prisma client everywhere in your  
**[1:54:55]** code but I think this is a cleaner  
**[1:54:56]** solution and it is actually recommended  
**[1:54:58]** in the best practices for next 13. great  
**[1:55:03]** um and next thing we have to do is we  
**[1:55:06]** have to create our next out file right  
**[1:55:09]** here now important thing I want to  
**[1:55:11]** notice  
**[1:55:13]** um as of what they date it is so as of  
**[1:55:17]** uh 27th of March 2023 next out does not  
**[1:55:22]** support the app API folder here so we  
**[1:55:26]** cannot just create a next out file  
**[1:55:28]** inside app folder this is the only  
**[1:55:30]** instance where we still need to use the  
**[1:55:33]** pages folder but don't worry the pages  
**[1:55:35]** API folder will not be deprecated for a  
**[1:55:38]** very long time because of the because of  
**[1:55:40]** the migration period that next 13 needs  
**[1:55:43]** to allow so let's go ahead and let's  
**[1:55:46]** create a new folder and let's name it  
**[1:55:48]** Pages this is already familiar to you if  
**[1:55:50]** you're coming from next to 12. and  
**[1:55:52]** inside of that create a new folder  
**[1:55:55]** called API and inside of that create a  
**[1:55:58]** new file open square brackets and write  
**[1:56:01]** dot dot dot next out an outside  
**[1:56:05]** squarebrackets.ds like this I actually  
**[1:56:07]** made a mistake here and it should be  
**[1:56:09]** inside out folder like on the picture  
**[1:56:11]** but we're gonna fix that later but you  
**[1:56:13]** can do it now if you want to great  
**[1:56:15]** and and what I want to do now is I want  
**[1:56:18]** to create uh our uh next out config  
**[1:56:22]** great  
**[1:56:23]** so let's go ahead and let's write uh  
**[1:56:26]** export const out options which is going  
**[1:56:30]** to have a type of out options which you  
**[1:56:33]** can import from next out like this  
**[1:56:37]** and let's just open this object right  
**[1:56:39]** here and let's give it an adapter so  
**[1:56:41]** adapter which we're going to use is a  
**[1:56:43]** Prisma adapter which you can import from  
**[1:56:46]** at next dash out slash Prisma adapter  
**[1:56:49]** which is from one of the packages we  
**[1:56:50]** installed before and this Prisma adapter  
**[1:56:53]** needs to accept our Prisma client which  
**[1:56:55]** we created right here so let's go ahead  
**[1:56:58]** and import that import Prisma from  
**[1:57:03]** Prisma VB like that and then you can  
**[1:57:07]** pass in Prisma like that great now let's  
**[1:57:11]** write our providers so providers  
**[1:57:14]** we're gonna have a GitHub provider and  
**[1:57:17]** you can import GitHub Provider from the  
**[1:57:20]** following import GitHub Provider from  
**[1:57:23]** next dash out slash providers slash  
**[1:57:26]** GitHub like this and while we are here  
**[1:57:29]** let's also import Google provider so  
**[1:57:32]** Google  
**[1:57:33]** Provider from next dash out slash  
**[1:57:35]** providers slash Google like this great  
**[1:57:38]** let's go back into git Club provider  
**[1:57:40]** right here and you can open an object  
**[1:57:43]** inside its function and it's going to  
**[1:57:45]** accept a client ID  
**[1:57:48]** which is a type of process that  
**[1:57:51]** environment.github underscore ID which  
**[1:57:53]** we're going to pass as string  
**[1:57:55]** and below that it is going to accept  
**[1:57:57]** client secret so client secret is going  
**[1:58:01]** to be process.environment that GitHub  
**[1:58:04]** underscore secret we're going to add  
**[1:58:06]** this environment variables later great  
**[1:58:08]** and that's it for GitHub provider and  
**[1:58:11]** now let's copy and paste this and just  
**[1:58:13]** replace this with Google provider  
**[1:58:16]** and instead of git Club ID here we're  
**[1:58:18]** going to use Google underscore client  
**[1:58:20]** underscore ID and instead of client  
**[1:58:23]** secret which is Google which is gitlab  
**[1:58:25]** secret here we're going to use Google  
**[1:58:26]** underscore client underscore  
**[1:58:29]** secret like that  
**[1:58:31]** great and now let's add our credentials  
**[1:58:35]** provider so go ahead and write  
**[1:58:36]** credentials  
**[1:58:40]** which you can import from the same way  
**[1:58:42]** we did with this so right then chose  
**[1:58:46]** Provider from Nextel provider slash  
**[1:58:49]** credentials like this  
**[1:58:52]** open this functions object as well  
**[1:58:55]** and let's give it some options so name  
**[1:58:58]** is going to be credentials like this  
**[1:59:02]** credentials are going to be email and  
**[1:59:04]** password  
**[1:59:06]** email is going to have a label  
**[1:59:09]** of the email and a type  
**[1:59:12]** text  
**[1:59:14]** and it's also going to have a password  
**[1:59:17]** label is going to be password and type  
**[1:59:21]** is going to be password  
**[1:59:25]** the next field in prudentials provider  
**[1:59:28]** is going to be an async function  
**[1:59:31]** authorize  
**[1:59:33]** which is going to pass credentials to us  
**[1:59:36]** like this and you can open the function  
**[1:59:39]** like that and first let's check whether  
**[1:59:41]** we have email and password passed so if  
**[1:59:44]** there is no credentials question mark  
**[1:59:46]** dot email or if there is no credentials  
**[1:59:50]** question mark dot password in that case  
**[1:59:52]** we can just throw new error  
**[1:59:56]** invalid credentials so these credentials  
**[2:00:00]** are going to be whatever the user's  
**[2:00:01]** input is so if user forgets to enter  
**[2:00:03]** password or email we'll throw an error  
**[2:00:06]** that we are missing these credentials  
**[2:00:08]** great now let's go ahead and let's find  
**[2:00:13]** the user using our credentials email so  
**[2:00:16]** we're going to write const user is equal  
**[2:00:18]** to await Prisma dot user how does Prisma  
**[2:00:23]** how to complete this user well because  
**[2:00:25]** we run MPX Prisma DB push and we have  
**[2:00:29]** defined our user in schema Prisma right  
**[2:00:32]** here so that's the amazing thing about  
**[2:00:34]** Prisma it offers us type safety in our  
**[2:00:38]** models so you can write user dot find  
**[2:00:41]** unique  
**[2:00:43]** where  
**[2:00:44]** email is equal to  
**[2:00:47]** credentials.email like that great  
**[2:00:51]** and now we're going to check whether  
**[2:00:52]** this user actually exists so if we don't  
**[2:00:56]** have the user or if the user does not  
**[2:01:00]** have hashed password we're going to  
**[2:01:03]** throw new error invalid credentials  
**[2:01:07]** again so if the user that we found is  
**[2:01:12]** invalid by not having a hashed password  
**[2:01:13]** which means there is a mistake in how  
**[2:01:16]** the user is trying to log in or if there  
**[2:01:19]** is no user at all that means that this  
**[2:01:20]** email that user entered does not exist  
**[2:01:22]** in that case we throw an error and now  
**[2:01:26]** let's check and compare if uh the  
**[2:01:28]** password that user entered is actually  
**[2:01:30]** correct for that we're going to write  
**[2:01:32]** the variable const is correct password  
**[2:01:36]** is equal to a weight bcrypt dot compare  
**[2:01:40]** and the first argument in big crypto  
**[2:01:42]** let's import B group before we continue  
**[2:01:45]** so go ahead and write import bcrip from  
**[2:01:49]** decrypt like this great if you're having  
**[2:01:52]** an underline here saying that there are  
**[2:01:54]** no types make sure you install npm  
**[2:01:57]** install uh Dash capital D B Crypt types  
**[2:02:00]** if you're seeing it like this that means  
**[2:02:02]** everything is okay all right and in this  
**[2:02:05]** bcpt compare we're going to pass  
**[2:02:08]** credentials.password and we're going to  
**[2:02:09]** compare it with user.hash password which  
**[2:02:12]** is one of the fields that we have if you  
**[2:02:14]** remember when we initialized our Prisma  
**[2:02:16]** schema great and now let's check if the  
**[2:02:19]** password is not correct so if  
**[2:02:21]** exclamation point is correct password in  
**[2:02:25]** that case we can throw another error  
**[2:02:28]** again invalid credentials because the  
**[2:02:30]** password that user entered does not  
**[2:02:33]** match the hashed password which we have  
**[2:02:34]** in the database great and in the end  
**[2:02:37]** just return user so if it passed all of  
**[2:02:41]** this validation then we are safe to give  
**[2:02:43]** the user back to our client great  
**[2:02:47]** now let's go to the end of this array of  
**[2:02:50]** providers right here  
**[2:02:52]** and let's write pages  
**[2:02:55]** sign in  
**[2:02:57]** and just write slash so whenever any  
**[2:02:59]** error happens or if we use a weird types  
**[2:03:03]** of callbacks for example it's going to  
**[2:03:05]** redirect to our slash page which is our  
**[2:03:07]** out page because we don't have a  
**[2:03:10]** specific out page we use this main page  
**[2:03:13]** with the navbar uh to see our login and  
**[2:03:17]** register models right here  
**[2:03:19]** all right and now right here I want you  
**[2:03:22]** to write a debug  
**[2:03:24]** process.environment.node environment is  
**[2:03:27]** equal to development so you only want to  
**[2:03:30]** enable debug if you are in development  
**[2:03:32]** this is going to help you because you  
**[2:03:34]** will see some errors in the terminal  
**[2:03:35]** which you otherwise would not see for  
**[2:03:38]** this session you're going to use  
**[2:03:39]** strategy jvt like this  
**[2:03:44]** and let's just pass in a secret  
**[2:03:48]** process.environment dot next out  
**[2:03:51]** underscore secret like this great and  
**[2:03:55]** now let's just export default next out  
**[2:03:58]** which you can import from next out slash  
**[2:04:02]** next  
**[2:04:04]** actually not from slash next so just  
**[2:04:06]** from next out like this so import next  
**[2:04:09]** out from next out and you can actually  
**[2:04:11]** combine this without options right here  
**[2:04:13]** so I'm gonna write next out comma out  
**[2:04:17]** options and I will remove this option at  
**[2:04:19]** the bottom so next out is imported from  
**[2:04:22]** next out right here the same as out  
**[2:04:24]** options  
**[2:04:26]** great so just confirm next out and out  
**[2:04:29]** options from next out right here and  
**[2:04:31]** it's important that at the end you use  
**[2:04:33]** export default next out and we need to  
**[2:04:36]** pass the options so open uh open the  
**[2:04:39]** function and write out options inside  
**[2:04:41]** great and out options is this object we  
**[2:04:45]** created right here and just save the  
**[2:04:48]** file and now let's add some environment  
**[2:04:50]** variables which we're going to need for  
**[2:04:52]** now we don't have to add this we're  
**[2:04:54]** going to create that in the next part  
**[2:04:55]** but one we definitely need is next out  
**[2:04:57]** underscore secret so go back into your  
**[2:05:01]** dot environment file right here and just  
**[2:05:03]** add next Out secret like this  
**[2:05:07]** that is going to be our secret great and  
**[2:05:10]** now let's actually go ahead and let's  
**[2:05:12]** just keep our project running  
**[2:05:15]** so we can catch any errors on time  
**[2:05:20]** great  
**[2:05:21]** you can refresh your localhost 3000  
**[2:05:25]** and just wait for it to compile  
**[2:05:27]** great and now I'm going to close the  
**[2:05:29]** terminal and what we're going to create  
**[2:05:31]** now is this API route which we actually  
**[2:05:34]** use in our register model so if you  
**[2:05:38]** remember last time we pointed an axis at  
**[2:05:40]** postcode to slash API slash register so  
**[2:05:44]** let's see how we can create a post route  
**[2:05:48]** in our new app API folder so first of  
**[2:05:51]** all you can remove this hello folder  
**[2:05:53]** right here we're not gonna need this  
**[2:05:55]** hello folder and now let's create a new  
**[2:05:58]** folder called register  
**[2:06:00]** and inside of that let's create a new  
**[2:06:03]** file called route.ds great and now let's  
**[2:06:08]** write the following export asynchronous  
**[2:06:11]** function  
**[2:06:12]** post so this is amazing thing what we  
**[2:06:16]** can do in the new route handlers we can  
**[2:06:17]** finally Define custom post get patch  
**[2:06:20]** Boot and the lid options you no longer  
**[2:06:22]** have to use request method in a switch  
**[2:06:24]** method great so our post is going to  
**[2:06:28]** provide us with a request which is a  
**[2:06:30]** type of request like this  
**[2:06:32]** let's open this function and let's see  
**[2:06:35]** how we can get our body so in order to  
**[2:06:38]** get our request body we're actually  
**[2:06:39]** going to use con's body is equal to a  
**[2:06:42]** weight  
**[2:06:43]** request.json like this and then we're  
**[2:06:46]** going to extract all of the fields we  
**[2:06:48]** need from our body and that is email  
**[2:06:51]** name password from body like this and  
**[2:06:56]** now let's hash our password so const  
**[2:06:58]** password is equal to await requip let's  
**[2:07:03]** import decrypt at the top  
**[2:07:05]** so import decrypt from decrypt  
**[2:07:10]** and this liquid function is going to  
**[2:07:12]** accept the user enter password and  
**[2:07:15]** encrypt it and just make sure you write  
**[2:07:17]** bigcrypt dot hash like this so not just  
**[2:07:21]** pick Crypt hash password is await bcrypt  
**[2:07:23]** dot hash pass in the user password and  
**[2:07:26]** some settings to encrypt it great and  
**[2:07:29]** now let's create our user const user is  
**[2:07:32]** await is equal to await Prisma and now  
**[2:07:35]** let's import our Prisma so import Prisma  
**[2:07:38]** from  
**[2:07:42]** Prisma VB  
**[2:07:45]** so let's write await prisma.user.create  
**[2:07:49]** data and let's give it the data of email  
**[2:07:52]** name and password my apologies hash  
**[2:07:56]** password so we are not storing password  
**[2:07:58]** in the database we are storing the hash  
**[2:08:00]** password so user is going to be a new  
**[2:08:03]** user with the data of email name and  
**[2:08:05]** hash password great  
**[2:08:07]** and now to return the response we have  
**[2:08:09]** to use next response so just write  
**[2:08:11]** return next response which you can  
**[2:08:14]** import from next slash server so  
**[2:08:17]** nextresponse.json user like this great  
**[2:08:21]** and now our route should be ready make  
**[2:08:25]** sure your project is running so I'm  
**[2:08:26]** gonna expand this a little bit just  
**[2:08:29]** refresh to make sure everything is  
**[2:08:30]** running if you if it isn't just run npm  
**[2:08:32]** run Dev and I'm going to open my network  
**[2:08:34]** tab right here to see if maybe we have  
**[2:08:36]** an error and let's click sign up now I'm  
**[2:08:39]** going to create an email with Antonio  
**[2:08:41]** mail.com my name is going to be Antonio  
**[2:08:44]** and my password is going to be one two  
**[2:08:45]** three three two one I'm gonna click  
**[2:08:47]** continue and you can see it pointed at  
**[2:08:49]** our register right here  
**[2:08:51]** and just like that we get a 200 success  
**[2:08:54]** and let's see if we can actually see a  
**[2:08:57]** preview and we can we have created our  
**[2:09:00]** user amazing job and let's head back  
**[2:09:02]** into our database here and let's quick  
**[2:09:04]** refresh  
**[2:09:07]** and if you load the users you can see we  
**[2:09:10]** have successfully created an Antonia  
**[2:09:12]** user with Antonio email and hashed  
**[2:09:14]** password and default set created at an  
**[2:09:16]** updated Fields great amazing job in the  
**[2:09:20]** next part of the tutorial we're gonna  
**[2:09:22]** finish the login and we're also going to  
**[2:09:24]** enable social sign in  
**[2:09:28]** so in this part of the tutorial we're  
**[2:09:30]** going to enable our login model which we  
**[2:09:33]** didn't have until now so in order to do  
**[2:09:35]** that first let's create a hook which  
**[2:09:38]** will control whether our model is opened  
**[2:09:40]** or closed so let's go into app books and  
**[2:09:43]** let's copy this use register model right  
**[2:09:46]** here and let's rename it to use login  
**[2:09:49]** model  
**[2:09:50]** and let's also rename the store and the  
**[2:09:53]** function so I'm just going to use this  
**[2:09:55]** to rename it to login model like this so  
**[2:09:59]** we have login model store use login  
**[2:10:01]** model and use login model everything  
**[2:10:03]** else is exactly the same so we  
**[2:10:05]** controller is open and we have two  
**[2:10:07]** functions on open and on close which  
**[2:10:10]** switch is open to either true or false  
**[2:10:12]** depending on wall function we call make  
**[2:10:15]** sure you save this file great  
**[2:10:18]** and now I'm going to close everything  
**[2:10:20]** here and I'm going to go into components  
**[2:10:23]** models and I'm going to copy register  
**[2:10:25]** model and I'm going to rename it login  
**[2:10:29]** model and we're gonna have to do some  
**[2:10:31]** changes it's not exactly the same so  
**[2:10:33]** let's start with the simple things let's  
**[2:10:35]** rename the component into login model  
**[2:10:39]** like this and let's make sure we export  
**[2:10:42]** default login model like that great  
**[2:10:47]** and now  
**[2:10:48]** what we need to do is we have to find a  
**[2:10:52]** way to enable this model so to do that  
**[2:10:54]** first I'm going to close everything and  
**[2:10:57]** I'm gonna go into app layout.tsx right  
**[2:11:00]** here and exactly where we added the  
**[2:11:02]** register model let's just copy and paste  
**[2:11:04]** and add login model which you can import  
**[2:11:06]** from dot slash components models login  
**[2:11:09]** model let's just put them together so  
**[2:11:11]** they're right here great  
**[2:11:14]** now let's go back into our login model  
**[2:11:16]** and we have to change what controls  
**[2:11:18]** whether this model is opened or closed  
**[2:11:20]** so instead of register model right here  
**[2:11:22]** don't delete this because we are going  
**[2:11:24]** to need it to switch to register model  
**[2:11:26]** but below that just add const a login  
**[2:11:28]** model is equal to use login model  
**[2:11:31]** which you can import from App slash  
**[2:11:34]** slash app slash hooks use login model  
**[2:11:36]** let's put that right here so they the  
**[2:11:40]** controls are together and now we're  
**[2:11:42]** going to use this login model all the  
**[2:11:44]** way to the bottom where we have our  
**[2:11:46]** model component and we're going to  
**[2:11:47]** replace all of this so register model is  
**[2:11:49]** open and register model on close it's  
**[2:11:52]** actually going to be login model  
**[2:11:54]** all right and we are still not seeing  
**[2:11:56]** anything here so let's close everything  
**[2:11:59]** up and let's go into app components  
**[2:12:02]** navbar user menu right here  
**[2:12:05]** and you can already guess so we have to  
**[2:12:08]** do this same thing for the login menu  
**[2:12:10]** item right here and for that we're going  
**[2:12:11]** to need a login model so go to the top  
**[2:12:14]** and just as you did with register model  
**[2:12:16]** write login model is equal to use login  
**[2:12:19]** model and it's going to be imported  
**[2:12:21]** right here let's keep them together like  
**[2:12:23]** that and now we're going to use this  
**[2:12:25]** login model in this menu item on click  
**[2:12:28]** so login model dot on open  
**[2:12:31]** great and now if you actually try and  
**[2:12:34]** click login you can see we have the  
**[2:12:36]** exact same model open because remember  
**[2:12:37]** we copy and pasted it but now we can  
**[2:12:40]** keep it open and we can go back into  
**[2:12:41]** components models register model and  
**[2:12:45]** let's actually write some changes so  
**[2:12:47]** first thing let's give it a different  
**[2:12:48]** title it's not register it's login  
**[2:12:52]** and I made a mistake I opened the  
**[2:12:54]** register model my bad so make sure you  
**[2:12:57]** go into login model right here they look  
**[2:12:59]** exactly the same sorry for the confusion  
**[2:13:01]** so just to confirm go into components  
**[2:13:03]** models login model right here and  
**[2:13:05]** replace the title of register with login  
**[2:13:09]** and now you're gonna see the login right  
**[2:13:11]** here great and now let's just modify our  
**[2:13:15]** body content so find the body content  
**[2:13:17]** right here and instead of Welcome to  
**[2:13:20]** Airbnb we're gonna write welcome back  
**[2:13:22]** and instead of create an account we're  
**[2:13:24]** gonna write  
**[2:13:25]** login to your account like that  
**[2:13:29]** so we get a bit of a different message  
**[2:13:30]** and next we don't need the name input  
**[2:13:33]** anymore so let's go ahead and remove  
**[2:13:35]** that  
**[2:13:36]** great so now we just have email and  
**[2:13:38]** password and let's go to the top right  
**[2:13:40]** here and we also no longer need the name  
**[2:13:43]** in our field values here I made a  
**[2:13:46]** mistake and I removed the email instead  
**[2:13:47]** of name but don't worry your code is  
**[2:13:49]** still going to work even with that but  
**[2:13:51]** it should look like default values on  
**[2:13:53]** the picture you can fix that now or you  
**[2:13:55]** can wait till we fix it together later  
**[2:13:57]** so you can go ahead and remove that as  
**[2:13:59]** well and now instead of calling axis  
**[2:14:02]** that post to the register function we  
**[2:14:05]** have to replace it by using the sign in  
**[2:14:07]** option from next out so let's go here to  
**[2:14:10]** the top  
**[2:14:11]** and let's import I'm just gonna write  
**[2:14:13]** here at the top so you can see better  
**[2:14:14]** let's import sign in from  
**[2:14:18]** next dash out slash react like this  
**[2:14:22]** great and we're going to use this sign  
**[2:14:25]** in option instead so let's find our on  
**[2:14:28]** submit function right here great and I'm  
**[2:14:32]** just going to remove all of this and  
**[2:14:34]** we're going to write the following so  
**[2:14:35]** we're going to use sign in and we're  
**[2:14:36]** going to use credentials and we're going  
**[2:14:39]** to pass  
**[2:14:40]** dot dot data so we can count that this  
**[2:14:43]** data is only going to have name and  
**[2:14:45]** password which is exactly what we need  
**[2:14:47]** in our sign-in how do we know that well  
**[2:14:49]** if you go back into Pages next out right  
**[2:14:51]** here you can see that we have email and  
**[2:14:54]** password for our credentials provider  
**[2:14:56]** great  
**[2:14:57]** so we have email and password Here and  
**[2:14:59]** Now Let's just add redirect false no  
**[2:15:02]** need to redirect after that then let's  
**[2:15:04]** write dot then call back  
**[2:15:08]** and let's write set is loading the boss  
**[2:15:11]** right here  
**[2:15:13]** and then we're going to check if the  
**[2:15:15]** Callback went all right so if all back  
**[2:15:17]** question mark dot okay so if we have  
**[2:15:20]** successfully logged in in that case we  
**[2:15:22]** want gonna call our toast toast which  
**[2:15:25]** you already have imported uh from react  
**[2:15:28]** hot toast right here because we copied  
**[2:15:30]** this whole component from react from a  
**[2:15:33]** register model toast that success  
**[2:15:36]** logged in like that and we're gonna do a  
**[2:15:39]** router that refresh  
**[2:15:42]** we don't have our router so you should  
**[2:15:44]** get an error here so let's add the  
**[2:15:46]** router right here at the top cons router  
**[2:15:48]** is equal to use router from next slash  
**[2:15:51]** navigation and make sure you write it  
**[2:15:52]** like this so const router is equal use  
**[2:15:54]** router and X execute that function and  
**[2:15:58]** use router is imported from next slash  
**[2:16:00]** navigation not the next slash router  
**[2:16:02]** that is the old way of doing it in the  
**[2:16:04]** new way we're using slash navigation  
**[2:16:06]** like that and then we can use this  
**[2:16:08]** router to trigger router that refresh  
**[2:16:11]** which is going to  
**[2:16:12]** um  
**[2:16:13]** update all of our settings sorry all of  
**[2:16:16]** our active values here you're gonna see  
**[2:16:18]** why we need that once we add the current  
**[2:16:19]** user which is actually a really cool  
**[2:16:22]** thing I'm going to show you that uh okay  
**[2:16:24]** and after that I want to close this  
**[2:16:25]** model so login model dot on closed like  
**[2:16:28]** that great and I'm gonna write if  
**[2:16:31]** callback question mark error so if we  
**[2:16:34]** have an error happening well I clicked  
**[2:16:36]** something sorry so if callback error in  
**[2:16:39]** that case we're going to write post that  
**[2:16:41]** error  
**[2:16:42]** pull back that error like that  
**[2:16:45]** so we're actually gonna provide this uh  
**[2:16:47]** with the proper error great now let's go  
**[2:16:50]** ahead and let's test this  
**[2:16:52]** I'm going to close this  
**[2:16:54]** I'm going to open my network tab right  
**[2:16:56]** here  
**[2:16:58]** and if you remember last time I created  
**[2:17:01]** Antonio mail.com with the password one  
**[2:17:04]** two three three two one  
**[2:17:06]** all right and we get an error so let's  
**[2:17:09]** see what's going on  
**[2:17:11]** all right so it's a very simple fix  
**[2:17:14]** we put our out next out right here in  
**[2:17:18]** the wrong directory so just to make  
**[2:17:19]** everything easier let's close everything  
**[2:17:21]** let's go into Pages API and I forgot we  
**[2:17:24]** did not put this in API we put this in  
**[2:17:27]** another folder called out so in API  
**[2:17:29]** create a new folder called out like this  
**[2:17:32]** and drag and drop this next out file  
**[2:17:35]** into that folder and click move so you  
**[2:17:38]** should have Pages slash API slash out  
**[2:17:40]** and inside of that you should have the  
**[2:17:42]** next out.ds file right here great now  
**[2:17:46]** let's go ahead and let's try this again  
**[2:17:48]** so I'm gonna go to my logo host 3000  
**[2:17:51]** here  
**[2:17:54]** and I'm going to click login  
**[2:17:59]** and let's click continue and just like  
**[2:18:03]** that we get our success message logged  
**[2:18:05]** in great but we currently don't know  
**[2:18:08]** that we are logged in there is no way of  
**[2:18:10]** seeing that right so I'm going to show  
**[2:18:11]** you a really really cool way of how you  
**[2:18:15]** can fetch the current user in next 13  
**[2:18:17]** using server components so let's go  
**[2:18:19]** ahead and let's close everything up and  
**[2:18:22]** let's go into app and let's go and  
**[2:18:25]** create a new folder called actions and  
**[2:18:28]** inside of that folder create a new file  
**[2:18:30]** get current user.ds like that  
**[2:18:34]** so inside of get current user action  
**[2:18:38]** right here you're gonna write the  
**[2:18:40]** following we're going to import  
**[2:18:42]** get server session from next dash out  
**[2:18:46]** slash next like this  
**[2:18:49]** and then we're going to import our out  
**[2:18:51]** options so import  
**[2:18:53]** out options from add slash Pages slash  
**[2:18:57]** API slash out and you can open these  
**[2:19:00]** curly brackets and write a dot dot dot  
**[2:19:02]** next out because that is the exact name  
**[2:19:04]** of our route if you go into Pages its  
**[2:19:06]** Pages slash API slash out square  
**[2:19:09]** brackets maxed out so make sure you  
**[2:19:11]** import it like this and how do we have  
**[2:19:13]** these out options well just make sure  
**[2:19:15]** that you separately export this out  
**[2:19:18]** options constant and you export default  
**[2:19:20]** the next out right here so that's why we  
**[2:19:23]** needed to separate these out options  
**[2:19:25]** here all right now let's continue  
**[2:19:27]** writing our get current user here and  
**[2:19:30]** we're also going to need Prisma so  
**[2:19:31]** import Prisma  
**[2:19:33]** from  
**[2:19:35]** flash app slash Libs  
**[2:19:38]** slash Prisma VD like that  
**[2:19:41]** and now let's write a quick function to  
**[2:19:43]** get our session so export  
**[2:19:48]** async function  
**[2:19:51]** yes session  
**[2:19:53]** and just return  
**[2:19:55]** await get server session and pass in the  
**[2:19:58]** out options right here like that and now  
**[2:20:01]** let's write our get current user  
**[2:20:03]** function export default async function  
**[2:20:07]** get current user  
**[2:20:11]** open a try and catch block  
**[2:20:13]** and let's handle the error so catch  
**[2:20:16]** error which is a type of any  
**[2:20:18]** just return null I don't want to throw  
**[2:20:21]** any errors for this get current user  
**[2:20:23]** because this is not an API call don't  
**[2:20:25]** get this confused this is a direct  
**[2:20:27]** communication with the database through  
**[2:20:29]** our server component so I don't want to  
**[2:20:32]** throw any errors to unnecessarily break  
**[2:20:34]** it we're rather going to use  
**[2:20:35]** conditionals to fix that great now let's  
**[2:20:38]** initiate our sessions account session is  
**[2:20:40]** equal to await get session  
**[2:20:43]** what is this get session well make sure  
**[2:20:45]** it's this function you created right  
**[2:20:47]** here which uses get server session with  
**[2:20:49]** the out options and this is how we get  
**[2:20:52]** our session in our server components and  
**[2:20:55]** now we're going to use that session to  
**[2:20:56]** find the current user but first let's  
**[2:20:58]** check if the session is correct so if  
**[2:21:00]** there is no session question mark the  
**[2:21:02]** app user question mark.email  
**[2:21:04]** return null this session does not  
**[2:21:07]** actually exist and now let's find the  
**[2:21:09]** current user so cons current user is  
**[2:21:12]** equal to await  
**[2:21:14]** risma.user.find unique  
**[2:21:16]** where  
**[2:21:19]** email is equal to  
**[2:21:22]** session.user.email as string like this  
**[2:21:26]** now let's check if we don't have the  
**[2:21:28]** current user so if there is no current  
**[2:21:29]** user we're also going to return now and  
**[2:21:33]** if all of that checks have passed you  
**[2:21:35]** can just write return current user like  
**[2:21:37]** this  
**[2:21:38]** great and now where are we going to use  
**[2:21:41]** this get current user function well this  
**[2:21:43]** is really really cool let's close  
**[2:21:45]** everything and let's go into Pages  
**[2:21:47]** layout.vsx layout date.dsx is by default  
**[2:21:51]** a server component so you can feel  
**[2:21:55]** completely free to write you could have  
**[2:21:58]** written this entire get you get user  
**[2:22:00]** action inside of this function right  
**[2:22:03]** here but just because of the nicer  
**[2:22:05]** structure I separated them so what  
**[2:22:07]** you're going to write here is const  
**[2:22:09]** current user is equal to await get  
**[2:22:12]** current user and you can import get  
**[2:22:15]** current user from dot slash X and action  
**[2:22:17]** slash get current user now of course if  
**[2:22:19]** we are using a weight that means we have  
**[2:22:21]** to transform our root layout function to  
**[2:22:23]** be an asynchronous function like that  
**[2:22:25]** great and now we're going to use this  
**[2:22:28]** current user which we just that easily  
**[2:22:31]** got in our server component and we're  
**[2:22:33]** gonna pass it to the nav bar right here  
**[2:22:35]** so go ahead and write current user  
**[2:22:38]** basically of the current user like that  
**[2:22:41]** and of course we don't have the type for  
**[2:22:44]** that so let's go into our components  
**[2:22:46]** let's go into navbar and let's go into  
**[2:22:50]** navbar.tsx right here and let's create  
**[2:22:52]** an interface so interface  
**[2:22:56]** navbar props  
**[2:22:58]** current user  
**[2:22:59]** isn't optional because remember it can  
**[2:23:01]** be null and you can actually use user  
**[2:23:04]** from at Prisma slash client this was  
**[2:23:07]** generated once you run once you have run  
**[2:23:10]** npx Prisma DB push so you can actually  
**[2:23:13]** use the very same user type that you  
**[2:23:15]** defined in your Prisma schema which is  
**[2:23:17]** really really cool and you also have to  
**[2:23:20]** add a pipe now  
**[2:23:22]** like this great and now let's assign  
**[2:23:25]** this it's a react FC  
**[2:23:28]** and let's extract it from here current  
**[2:23:30]** user like that and let's actually write  
**[2:23:33]** console log  
**[2:23:35]** current user to see what's going on so  
**[2:23:38]** I'm going to extend this right here I'm  
**[2:23:41]** gonna refresh  
**[2:23:44]** and you can see we have our logged in  
**[2:23:47]** current user without an API call I think  
**[2:23:49]** that is absolutely amazing so what this  
**[2:23:52]** goes to show is you can just as easily  
**[2:23:54]** as you've written this get current user  
**[2:23:56]** you could have literally written cons  
**[2:23:58]** current user is equal to await Prisma  
**[2:24:01]** dot user.find right you can you could  
**[2:24:04]** have written that here no problem but we  
**[2:24:07]** are using uh this separate action  
**[2:24:09]** because it's simply cleaner to do it  
**[2:24:11]** that way but you could have written this  
**[2:24:12]** entire thing inside of this render  
**[2:24:15]** function of root layout I think that is  
**[2:24:17]** absolutely amazing  
**[2:24:19]** um and now what we're gonna do  
**[2:24:21]** we're going to close everything and  
**[2:24:23]** we're going to use this current user to  
**[2:24:25]** display a logout function here so in  
**[2:24:28]** order to do that we have to pass the  
**[2:24:30]** current user to our user menu so let's  
**[2:24:32]** go into app components navbar navbar  
**[2:24:37]** right here you can remove the console  
**[2:24:39]** log and we're going to use this current  
**[2:24:41]** user to pass it the user menu like this  
**[2:24:46]** so let's create an interface here  
**[2:24:52]** my apologies user menu prox is the name  
**[2:24:55]** of the interface current user which is a  
**[2:24:57]** type of user from Prisma slash client or  
**[2:25:01]** null and it's also optional  
**[2:25:06]** and just assign this so react FC  
**[2:25:09]** user menu props and extract current user  
**[2:25:13]** like this  
**[2:25:15]** great and now let's use this current  
**[2:25:17]** user to display different menu items  
**[2:25:20]** depending on whether we are logged in or  
**[2:25:22]** not so go ahead and just above this  
**[2:25:24]** fragment here you're gonna write a  
**[2:25:26]** conditional if we have the current user  
**[2:25:28]** we're going to write something else  
**[2:25:30]** otherwise we can display these menu  
**[2:25:32]** items that's why we needed the fragment  
**[2:25:34]** because they're not under the same  
**[2:25:36]** because they don't have a parent like  
**[2:25:38]** this and let's just copy and paste this  
**[2:25:40]** right here  
**[2:25:41]** so it looks the same now  
**[2:25:43]** but we are actually going to change this  
**[2:25:45]** here so if we are logged in we're going  
**[2:25:48]** to display something different so  
**[2:25:50]** you can just replace this with an empty  
**[2:25:52]** function for now and like replace this  
**[2:25:54]** with an empty function as well if we are  
**[2:25:56]** logged in and the first label is  
**[2:25:58]** actually going to be my trips the second  
**[2:26:01]** is going to be my favorites  
**[2:26:04]** so you can already see what's going on  
**[2:26:06]** if you're logged in we're gonna display  
**[2:26:07]** completely different options we're gonna  
**[2:26:09]** display my favorites my reservations  
**[2:26:12]** being on display  
**[2:26:14]** my properties  
**[2:26:16]** we're gonna create URLs for that later  
**[2:26:18]** we're gonna create uh we're gonna offer  
**[2:26:21]** here Airbnb in my home  
**[2:26:24]** for mobile users because this Airbnb  
**[2:26:26]** your home button this disappears on  
**[2:26:28]** mobile and we're gonna have an HR here  
**[2:26:32]** and the last menu item  
**[2:26:36]** is actually going to be sign out  
**[2:26:39]** sorry log out like this and now  
**[2:26:42]** if I try and click you can see that we  
**[2:26:45]** have a completely different view we have  
**[2:26:47]** my trips favorites reservations  
**[2:26:48]** properties Airbnb my home and log out  
**[2:26:50]** and we no longer have login and sign up  
**[2:26:53]** options here so let's enable this log  
**[2:26:56]** out because it's the only thing we can  
**[2:26:57]** do for now in order to do that it's very  
**[2:26:59]** simple we're going to use sign out  
**[2:27:01]** function from next out slash react so  
**[2:27:04]** make sure that you have the import sign  
**[2:27:06]** out from next dash out slash react right  
**[2:27:09]** here and you execute it  
**[2:27:12]** like this so open an arrow function and  
**[2:27:15]** execute the sign out right like that  
**[2:27:16]** great and now we're going to click log  
**[2:27:19]** out right here  
**[2:27:22]** and you can see I'm logged out amazing  
**[2:27:25]** job and you can try again let's see like  
**[2:27:27]** this so I'm gonna write it  
**[2:27:30]** antonio.com123321 click continue and you  
**[2:27:33]** can see how fast this loaded because we  
**[2:27:35]** immediately fetch the current user from  
**[2:27:37]** the database from our layout server  
**[2:27:40]** component amazing job I think this is  
**[2:27:42]** really cool what we were able to do with  
**[2:27:44]** next routine and server components and  
**[2:27:46]** we're gonna do the very same thing to  
**[2:27:48]** load our listings there is not a single  
**[2:27:50]** get API endpoint in this entire project  
**[2:27:53]** because we do not need them at all that  
**[2:27:56]** is amazing in the next part of this  
**[2:27:58]** tutorial we're gonna finish our  
**[2:28:00]** authentication by enabling Google and  
**[2:28:02]** GitHub login  
**[2:28:05]** so before we add our social logins with  
**[2:28:08]** Google and GitHub I want to bring your  
**[2:28:10]** attention to something let's log in  
**[2:28:16]** and now what happens is we used a server  
**[2:28:19]** component called layout right here  
**[2:28:22]** to get our current user from the  
**[2:28:24]** database and we passed it to our client  
**[2:28:27]** component right here and it seems to  
**[2:28:30]** work just fine all right we are getting  
**[2:28:32]** this conditional different options if we  
**[2:28:35]** are logged in but if you take a look  
**[2:28:37]** into the console right here  
**[2:28:40]** you see we have a warning only plain  
**[2:28:43]** objects can be passed to client  
**[2:28:45]** components from server components date  
**[2:28:48]** objects are not supported so let's head  
**[2:28:51]** into our Prisma schema right here  
**[2:28:54]** and let's take a look at what are some  
**[2:28:56]** of the date options that we are passing  
**[2:28:58]** so we have email verified created at an  
**[2:29:00]** updated ad so in order to get rid of  
**[2:29:03]** this error which can cause errors with  
**[2:29:05]** Hydra hydration we have to do the  
**[2:29:08]** following let's go back and let's close  
**[2:29:10]** everything and let's go into app actions  
**[2:29:13]** get current user right here and instead  
**[2:29:16]** of just returning a planed current user  
**[2:29:18]** we can have to modify it a bit  
**[2:29:20]** open an object and spread the current  
**[2:29:23]** user inside  
**[2:29:25]** and now first thing we're going to  
**[2:29:26]** modify is created act so write created  
**[2:29:29]** at  
**[2:29:30]** is going to be current user dot Creator  
**[2:29:33]** at dot two ISO string like this  
**[2:29:37]** and next one is going to be updated at  
**[2:29:40]** so go ahead and write current user that  
**[2:29:42]** updated that to ISO string as well and  
**[2:29:46]** last one is going to be email verified  
**[2:29:49]** which is current user dot email verified  
**[2:29:55]** which is optional so you have to write a  
**[2:29:58]** question mark  
**[2:29:59]** dot to ISO string like this pipe pipe  
**[2:30:04]** now like that and that is the way we  
**[2:30:09]** want to pass our objects so now let's  
**[2:30:11]** take a look at something let's go into  
**[2:30:13]** layout right here and you can see we get  
**[2:30:16]** a typescript error because created at an  
**[2:30:19]** updated that an email verified are  
**[2:30:21]** strings but in navbar component if you  
**[2:30:24]** enter it you can see that our user  
**[2:30:26]** object expects email verified to be date  
**[2:30:28]** as well as created at an updated ad so  
**[2:30:31]** we have to create a save type using this  
**[2:30:35]** Prisma client user in order to do that  
**[2:30:38]** let's open everything and let's go into  
**[2:30:40]** app and create a new folder called types  
**[2:30:43]** and inside create a new file called  
**[2:30:46]** index.es  
**[2:30:48]** and now let's create our safe user so go  
**[2:30:51]** ahead and write the export type  
**[2:30:54]** save user is equal to Omit open point in  
**[2:30:59]** Brackets and inside in the first  
**[2:31:01]** parameter I'm going to write user from  
**[2:31:04]** add Prisma slash client right here and  
**[2:31:07]** we're going to meet created at pipe  
**[2:31:10]** updated at pipe  
**[2:31:13]** email  
**[2:31:14]** verified and we're going to replace  
**[2:31:17]** those values with our custom ones which  
**[2:31:20]** are created at  
**[2:31:22]** which is a type of string updated app  
**[2:31:25]** which is also a type of string and email  
**[2:31:27]** verified which is a type of string or  
**[2:31:30]** null like this  
**[2:31:33]** and now we can use this save user  
**[2:31:35]** instead so go back into components  
**[2:31:38]** navbar navbar right here and replace  
**[2:31:40]** user type with save user which you can  
**[2:31:44]** import from App slash types like this  
**[2:31:46]** and you can remove import user from  
**[2:31:48]** Prisma client like that and that fixes  
**[2:31:51]** our error here but we're still passing  
**[2:31:54]** current user to user menu so go into  
**[2:31:56]** navbar user menu here and do the very  
**[2:32:00]** same thing replace user with safe user  
**[2:32:03]** like this  
**[2:32:04]** then you can remove the user from Prisma  
**[2:32:06]** client and just make sure you import  
**[2:32:08]** save user from App slash types right  
**[2:32:10]** here and now if you go into your  
**[2:32:13]** terminal you can see even if we refresh  
**[2:32:15]** our warnings are gone because we have  
**[2:32:18]** successfully sanitized our current user  
**[2:32:21]** so we are not passing any of the  
**[2:32:23]** dangerous objects like date and  
**[2:32:25]** everything should work exactly the same  
**[2:32:27]** because well technically we just  
**[2:32:28]** modified the types and uh we modified  
**[2:32:32]** the way we return our action here in a  
**[2:32:35]** very very simple way so just make sure  
**[2:32:37]** it looks exactly like this and this  
**[2:32:41]** current user email verified is optional  
**[2:32:43]** so make sure you put a question mark dot  
**[2:32:45]** to ISO string pipe pipe null at the end  
**[2:32:48]** great and now it's time to enable our  
**[2:32:52]** social logins and for that let's do  
**[2:32:55]** GitHub first because it's much simpler  
**[2:32:57]** so I'm going to log out for a second and  
**[2:32:59]** I'm gonna go into my GitHub right here  
**[2:33:01]** and I'm gonna go into my settings  
**[2:33:04]** and I'm going to go all the way down to  
**[2:33:06]** developer settings right here  
**[2:33:09]** now I'm going to go and click all out  
**[2:33:11]** apps here and I'm going to create a new  
**[2:33:13]** or out the app and I'm going to name it  
**[2:33:15]** Airbnb Dash video home page URL is going  
**[2:33:18]** to be HTTP  
**[2:33:19]** localhost 3000 like this and just copy  
**[2:33:23]** that for authorization callback URL as  
**[2:33:26]** well and click register application  
**[2:33:28]** great and now we have our client ID  
**[2:33:30]** right here so let's go into our  
**[2:33:32]** environment here and let's also open  
**[2:33:36]** our Pages next out right here so we need  
**[2:33:39]** GitHub ID and GitHub secret so let's add  
**[2:33:42]** that here  
**[2:33:47]** so for GitHub ID we can use this client  
**[2:33:49]** ID right here and click generate a new  
**[2:33:52]** client secret to get the client secret  
**[2:33:55]** and then you can copy the client's  
**[2:33:57]** secret and paste it here like that great  
**[2:34:00]** and now let's go back into app  
**[2:34:06]** components and first let's do the  
**[2:34:08]** register model so instead of these empty  
**[2:34:12]** functions here we're actually going to  
**[2:34:14]** replace this with sign in from next Dash  
**[2:34:17]** Outlet slash react so make sure you  
**[2:34:20]** import sign in from next dash out slash  
**[2:34:22]** react right here and let's go here to  
**[2:34:24]** the bottom and the sign in you can just  
**[2:34:27]** write GitHub like that and now let's  
**[2:34:31]** take a look I'm gonna click sign up and  
**[2:34:34]** I'm gonna click continue with GitHub  
**[2:34:37]** and what that does it opens the  
**[2:34:39]** authorize window and I'm going to click  
**[2:34:41]** authorize my name  
**[2:34:45]** and after that you can see that I'm  
**[2:34:47]** successfully logged in and now let's  
**[2:34:49]** take a look at here and let's refresh  
**[2:34:51]** everything here  
**[2:34:54]** and you can see I have a completely new  
**[2:34:56]** user here  
**[2:34:58]** which uses my email from GitHub right  
**[2:35:01]** here and I also have a new account for  
**[2:35:05]** GitHub right here and one cool thing  
**[2:35:07]** you're gonna notice here is that we  
**[2:35:09]** actually have an image from our GitHub  
**[2:35:11]** so I'm gonna go ahead and I'm gonna pass  
**[2:35:15]** our current user image to our Avatar  
**[2:35:18]** component right here so let's go into  
**[2:35:21]** components navbar user menu and we  
**[2:35:26]** already have the current user here so  
**[2:35:28]** all we have to do is find our Avatar and  
**[2:35:31]** let's pass in this source to be current  
**[2:35:34]** user question mark dot image like this  
**[2:35:37]** and now we have to add this source to  
**[2:35:40]** the Avatar component your avatar  
**[2:35:42]** component is in components Avatar right  
**[2:35:44]** here so let's write the interface Avatar  
**[2:35:47]** props  
**[2:35:48]** they have source which is an optional  
**[2:35:52]** string like this  
**[2:35:53]** and just pass  
**[2:35:56]** this props here  
**[2:36:00]** and let's just write the source like  
**[2:36:02]** that and we're going to write a  
**[2:36:04]** conditional here  
**[2:36:06]** so we're gonna either use a source or  
**[2:36:09]** we're gonna use this placeholder like  
**[2:36:12]** that and let's just also add a couple of  
**[2:36:14]** more types here so don't make it like  
**[2:36:17]** this make it string type null pipe  
**[2:36:20]** undefined like this so it fixes our type  
**[2:36:24]** error here and you might notice that we  
**[2:36:26]** get this error avatars that GitHub user  
**[2:36:29]** content is not configured under your  
**[2:36:30]** images in next dot config.js so let's go  
**[2:36:36]** ahead and copy this  
**[2:36:38]** avatars.githubusercontent.com I'm going  
**[2:36:40]** to zoom in so you can see we have to add  
**[2:36:42]** this hostname to list of our allowed  
**[2:36:45]** host names so close everything and go  
**[2:36:48]** into  
**[2:36:50]** next.config.js right here and outside  
**[2:36:53]** this experimental you're gonna add  
**[2:36:55]** images open an object and write a  
**[2:36:58]** domains and that is going to be an array  
**[2:37:00]** and the first thing in an array is going  
**[2:37:02]** to be Avatar that githubusercontent.com  
**[2:37:05]** and you can save and every time you  
**[2:37:07]** modify next.config.js make sure you shut  
**[2:37:10]** down the application and run it again  
**[2:37:12]** because it's not going to get updated by  
**[2:37:14]** hot reloading so just refresh your  
**[2:37:17]** localhost 3000  
**[2:37:18]** and just like that you can see that I'm  
**[2:37:21]** using the image from my current user  
**[2:37:23]** because I signed it with GitHub it  
**[2:37:25]** automatically added the image and I can  
**[2:37:27]** now use it here in user menu in my  
**[2:37:29]** avatar component great great job and now  
**[2:37:32]** we're gonna do the same thing for Google  
**[2:37:35]** but before we do that I'm gonna add  
**[2:37:38]** remember I just added this in app  
**[2:37:41]** components models register model so I  
**[2:37:44]** added this sign with GitHub only here  
**[2:37:46]** but I also want to add it in my login  
**[2:37:49]** model here so go into login model footer  
**[2:37:52]** content and just do the same thing for  
**[2:37:54]** GitHub so we use this sign in with Git  
**[2:37:57]** Club there as well all right and now  
**[2:38:00]** let's do the Google version of this so I  
**[2:38:03]** want you to Google Google developer  
**[2:38:05]** console and click on  
**[2:38:08]** console.cloud.google.com like this  
**[2:38:11]** and you will be greeted with probably a  
**[2:38:13]** similar screen you can see I'm here from  
**[2:38:15]** my last tutorial which is a Netflix  
**[2:38:17]** clone so all we have to do is Click  
**[2:38:19]** create new project right here I'm going  
**[2:38:22]** to name my project Airbnb Dash clone  
**[2:38:24]** organization is fine and click create  
**[2:38:27]** and just wait for a second for this  
**[2:38:30]** project to complete  
**[2:38:32]** and just click select project right here  
**[2:38:34]** if it doesn't offer you that you can  
**[2:38:37]** search for your project here make sure  
**[2:38:39]** you are in Airbnb clone like that and  
**[2:38:41]** now you can search here for API like  
**[2:38:44]** that  
**[2:38:45]** and just click on  
**[2:38:48]** enabled apis and services here  
**[2:38:53]** great and now what we're going to do is  
**[2:38:56]** first we're gonna create an all-out  
**[2:38:58]** consent screen so click on the sidebar  
**[2:39:00]** here on oauth consent screen  
**[2:39:02]** and let's click external so it's  
**[2:39:05]** available to any test user with the  
**[2:39:07]** Google account and click create  
**[2:39:11]** for the app name I'm just going to write  
**[2:39:13]** Airbnb clone  
**[2:39:16]** user support is going to be my email you  
**[2:39:19]** can leave all of this blank for now and  
**[2:39:21]** just make sure you fill the developer  
**[2:39:23]** contact information  
**[2:39:26]** and click save and continue  
**[2:39:30]** you can leave everything exactly at ease  
**[2:39:32]** and click save and continue here as well  
**[2:39:34]** and save and continue one more time and  
**[2:39:38]** that's it and now you can click on  
**[2:39:40]** credentials right here  
**[2:39:44]** great and now you want to click on  
**[2:39:46]** create credentials right here at the top  
**[2:39:48]** and create uh oauth client ID  
**[2:39:54]** for the application type select a web  
**[2:39:57]** application name can be web client one  
**[2:39:59]** and now let's just add authorized  
**[2:40:02]** redirect Uris so go ahead and write HTTP  
**[2:40:06]** slash localhost 3000 but it's not going  
**[2:40:10]** to be just this right slash API slash  
**[2:40:13]** out slash callback slash Google  
**[2:40:17]** like that  
**[2:40:18]** and just press create  
**[2:40:22]** and now we have our ID and our secret so  
**[2:40:26]** let's close everything here  
**[2:40:29]** and let's go into Pages next out to see  
**[2:40:32]** what we need we need Google client ID  
**[2:40:33]** and Google client secret so let's add  
**[2:40:35]** that in our environment file right here  
**[2:40:38]** Google client ID and Google client  
**[2:40:41]** Secret  
**[2:40:42]** great  
**[2:40:44]** and let's copy the client ID from here  
**[2:40:46]** let's paste it here  
**[2:40:48]** and let's do the same thing for client  
**[2:40:50]** secret right here  
**[2:40:52]** great and now before I do this I'm going  
**[2:40:56]** to log out first so always make sure  
**[2:40:58]** you're logged out when testing this all  
**[2:41:00]** out logins and because I'm using the  
**[2:41:04]** same email uh right this is my also my  
**[2:41:07]** email uh for Google I will actually  
**[2:41:10]** delete all of my accounts and my users  
**[2:41:13]** so I'm gonna head and delete this GitHub  
**[2:41:16]** user right here you don't have to do  
**[2:41:17]** this if you have different emails but  
**[2:41:19]** I'm just gonna do it so no problems  
**[2:41:21]** arrive and I'm gonna remove this account  
**[2:41:22]** as well  
**[2:41:24]** great  
**[2:41:26]** I'm gonna refresh here one more time  
**[2:41:29]** and now I'm gonna try and actually it  
**[2:41:32]** won't work why well because we have not  
**[2:41:33]** added anything so let's go into our  
**[2:41:35]** register model  
**[2:41:37]** cell models register model and just the  
**[2:41:40]** way we did with sign in GitHub we can  
**[2:41:42]** replace this empty function  
**[2:41:44]** with sign in Google like that  
**[2:41:48]** I'm just gonna refresh just to make sure  
**[2:41:50]** everything is up to date and I'm gonna  
**[2:41:52]** click up  
**[2:41:55]** all right let's open sign up again  
**[2:41:57]** and click continue with Google  
**[2:42:00]** and you can see that I have my account  
**[2:42:03]** right here  
**[2:42:04]** I'm gonna select it  
**[2:42:09]** and guess what we get another error why  
**[2:42:12]** well because we have a new image this  
**[2:42:14]** time from Google content so I'm going to  
**[2:42:16]** zoom in a bit again you can see it says  
**[2:42:18]** the same thing it did for GitHub  
**[2:42:20]** hostname  
**[2:42:22]** lh3.googleusercontent.com is not  
**[2:42:24]** configured under our next config.js so  
**[2:42:27]** just go ahead and copy this and go back  
**[2:42:29]** into your  
**[2:42:31]** next.config.js and add that as well and  
**[2:42:35]** as always remember to shut down the  
**[2:42:37]** application  
**[2:42:39]** and run Dev again and then you can  
**[2:42:42]** refresh your localhost  
**[2:42:45]** and just like that you can see how it  
**[2:42:47]** now loads but the very same image I have  
**[2:42:49]** in my Google Chrome right here amazing  
**[2:42:52]** amazing job you finished oauth and one  
**[2:42:56]** thing that's left to do is to add the  
**[2:42:59]** sign in  
**[2:43:00]** to login model as well so go into your  
**[2:43:03]** login model in components models login  
**[2:43:06]** model and just change this empty  
**[2:43:08]** function with sign in Google like that  
**[2:43:12]** I'm just gonna refresh this  
**[2:43:16]** now I'm gonna click login right here and  
**[2:43:19]** click continue with Google  
**[2:43:24]** and you can see I'm back and logged in  
**[2:43:26]** amazing amazing job and one thing you  
**[2:43:29]** might notice if this ever happens to you  
**[2:43:31]** you can see I have a quite of a  
**[2:43:33]** different font now uh that's because  
**[2:43:35]** nunito failed to load that this happened  
**[2:43:38]** to me a couple of times while using the  
**[2:43:40]** app directory all you have to do is  
**[2:43:41]** click on your next dot next right here  
**[2:43:44]** and just remove dot next and also make  
**[2:43:47]** sure to shut down the application  
**[2:43:51]** and just run end game Run Dev again  
**[2:43:56]** refresh your localhost  
**[2:43:59]** and that will create a new DOT next  
**[2:44:01]** folder for you which is basically  
**[2:44:03]** next.js cache  
**[2:44:07]** and you can see that my font is back on  
**[2:44:09]** if this didn't happen to you if your  
**[2:44:11]** phone stayed exactly the same throughout  
**[2:44:13]** this tutorial no problem you don't need  
**[2:44:14]** to remove this dot next file but if you  
**[2:44:16]** ever lose your phones and you cannot get  
**[2:44:19]** them back for any reason you can always  
**[2:44:21]** just remove dot next this is just a  
**[2:44:23]** cache and then you can run npm run Dev  
**[2:44:25]** again great great job you finished  
**[2:44:28]** authentication completely in the next  
**[2:44:31]** part of the tutorial we're gonna start  
**[2:44:33]** exploring uh listing creation  
**[2:44:36]** so before we move on to listing creation  
**[2:44:40]** I want to create a categories uh field  
**[2:44:43]** right here just below our nav bar so  
**[2:44:47]** let's go ahead and let's head into our  
**[2:44:49]** navbar  
**[2:44:50]** navbar.tsx right here and just outside  
**[2:44:54]** this container and outside of this div  
**[2:44:57]** create a new field categories just like  
**[2:45:01]** this and if you save we're gonna get an  
**[2:45:03]** error because categories is not defined  
**[2:45:06]** so let's go ahead and let's fix that by  
**[2:45:08]** creating a new component inside our  
**[2:45:11]** navbar so create a new component inside  
**[2:45:13]** components navbar folder called  
**[2:45:16]** categories  
**[2:45:18]** not DSX like that great and let's name  
**[2:45:22]** it categories  
**[2:45:25]** and just return an empty div now we can  
**[2:45:28]** go back into our nav bar right here and  
**[2:45:32]** import categories to fix this error  
**[2:45:34]** right here you can import categories  
**[2:45:36]** from dot slash categories because they  
**[2:45:38]** are in the same folder all right  
**[2:45:42]** and now what I want to do is I want to  
**[2:45:45]** add some styling to this so first let's  
**[2:45:47]** use our container component which you  
**[2:45:49]** can import from dot dot slash container  
**[2:45:51]** like this and inside that create a dip  
**[2:45:55]** and give you the following class names  
**[2:45:58]** so pt-4 Plex Flex Dash row  
**[2:46:03]** item slash Center justify Dash between  
**[2:46:07]** and overflow Dash X slash Auto like that  
**[2:46:11]** great and we are not seeing anything yet  
**[2:46:14]** and that's because well you can actually  
**[2:46:16]** see a small field here maybe you can see  
**[2:46:19]** it better on your own browser than on  
**[2:46:21]** mine so what we have to next is we have  
**[2:46:24]** to define a list of all of our  
**[2:46:26]** categories so let's go ahead and let's  
**[2:46:28]** do that so right here I'm going to  
**[2:46:30]** create a constant which I'm going to  
**[2:46:32]** export because we are going to reuse  
**[2:46:33]** this categories constant  
**[2:46:36]** um in some other places as well so let's  
**[2:46:38]** go ahead and write export cons  
**[2:46:40]** categories is going to be an array of  
**[2:46:43]** objects and the first object is going to  
**[2:46:46]** be Beach so go ahead and write Beach  
**[2:46:49]** like this and the item you're going to  
**[2:46:51]** use is TD Beach and we can import PB  
**[2:46:54]** Beach  
**[2:46:57]** from react Dash icon slash TV like that  
**[2:47:01]** great now uh let's also add a  
**[2:47:04]** description  
**[2:47:06]** which is going to be this property is  
**[2:47:09]** close to the bridge like that and we're  
**[2:47:13]** gonna use this uh to create our second  
**[2:47:16]** category as well which is going to be  
**[2:47:17]** windmills  
**[2:47:19]** and it's going to use an icon GI  
**[2:47:22]** windmill  
**[2:47:24]** and you can import that  
**[2:47:27]** GI wind you know from react Dash icons  
**[2:47:33]** slash GI like that great and let's  
**[2:47:37]** change this to this property has  
**[2:47:40]** windmills  
**[2:47:42]** so we're just adding some content so our  
**[2:47:45]** site doesn't look as Bland then we're  
**[2:47:48]** also going to add modern  
**[2:47:50]** and we're going to change this to MD  
**[2:47:53]** outline Villa like that  
**[2:47:56]** which you can also import  
**[2:48:00]** from react Dash icons  
**[2:48:03]** slash MD like this and let's give this a  
**[2:48:06]** description of this property is modern  
**[2:48:10]** for example okay now we have three of  
**[2:48:12]** these categories and before we go ahead  
**[2:48:14]** and add all of the categories which  
**[2:48:16]** we're gonna have uh I actually want to  
**[2:48:18]** map over this three and show you uh how  
**[2:48:21]** that is going to look like so go ahead  
**[2:48:23]** and write categories.map  
**[2:48:26]** item  
**[2:48:28]** up  
**[2:48:31]** and just go ahead and return a category  
**[2:48:33]** box which we are going to create  
**[2:48:38]** and inside of that first DB tech key  
**[2:48:40]** which is going to be item.label  
**[2:48:43]** and then pass it a actual label which is  
**[2:48:45]** also item.label and then pass the  
**[2:48:48]** description which is open that  
**[2:48:49]** description  
**[2:48:51]** and pass in an icon which is item dot  
**[2:48:54]** icon like that great and if we say we  
**[2:48:57]** get an error we just category box uh  
**[2:49:00]** does not exist so let's go ahead and  
**[2:49:03]** let's create a category box inside our  
**[2:49:05]** components because we're going to reuse  
**[2:49:06]** it so create a new file category box dot  
**[2:49:10]** PSX like that  
**[2:49:12]** let's just name it category box like  
**[2:49:15]** this and return a div and now let's go  
**[2:49:18]** back into components navbar categories  
**[2:49:20]** here and let's just import category box  
**[2:49:22]** from dot dot slash category box like  
**[2:49:26]** that and save the file  
**[2:49:29]** great  
**[2:49:31]** and just refresh one more time  
**[2:49:35]** all right uh and now let's actually  
**[2:49:39]** style this category box so it looks like  
**[2:49:42]** something all right so I'm going to go  
**[2:49:44]** into category box right here and first  
**[2:49:45]** let's create the interface for it so  
**[2:49:48]** interface category box props it's gonna  
**[2:49:52]** have an icon of Icon type which you can  
**[2:49:55]** import from Yak Dash icons uh it's gonna  
**[2:49:58]** have a label which is a type of string  
**[2:50:00]** uh and for now description is not going  
**[2:50:03]** to be needed in this part great and  
**[2:50:05]** let's just assign  
**[2:50:07]** this react.fc if you have category box  
**[2:50:10]** props and let's extract these values so  
**[2:50:13]** icon and label and I'm also going to add  
**[2:50:15]** another one I'm just going to be  
**[2:50:16]** selected which is an optional Boolean  
**[2:50:19]** like that and let's also use that as  
**[2:50:23]** well great all right and now it's  
**[2:50:26]** actually style this so in this div let's  
**[2:50:29]** give it a few class names so class name  
**[2:50:32]** it's going to be Flex Flex call items  
**[2:50:36]** slash Center justify Dash Center the app  
**[2:50:39]** dash 2p-3 border Dash B-2 hover  
**[2:50:43]** backslash neutral Dash 800 transition  
**[2:50:49]** enter sir  
**[2:50:51]** Dash pointer and now we're going to use  
**[2:50:54]** this selected to add some optional ones  
**[2:50:57]** so for that we have to replace this  
**[2:50:58]** class name annotation strings with curly  
**[2:51:00]** brackets and add annotation strings  
**[2:51:02]** inside  
**[2:51:07]** like that  
**[2:51:08]** and now we're going to get conditional  
**[2:51:10]** classes so selected  
**[2:51:13]** is going to create a border Dash B  
**[2:51:16]** neutral 800 otherwise border is going to  
**[2:51:19]** be transparent  
**[2:51:22]** like that so if we have selected it  
**[2:51:24]** border is going to be neutral 800  
**[2:51:26]** otherwise border is going to be  
**[2:51:27]** transparent and another selected  
**[2:51:30]** optional class name is going to be text  
**[2:51:33]** Dash neutral Dash 800 and otherwise it's  
**[2:51:37]** going to be tax Dash neutral Dash 500  
**[2:51:40]** like that and now inside what we're  
**[2:51:44]** going to put is the unactual icon so in  
**[2:51:47]** order to do that we need to give an  
**[2:51:48]** alias to our prop icon right here so  
**[2:51:50]** let's go ahead and write the icon in our  
**[2:51:53]** props right here  
**[2:51:55]** so put this double dot right here and a  
**[2:51:57]** capital icon so we can use it as a  
**[2:51:59]** component icon with a size of 26  
**[2:52:04]** and it's a self-plausing tag  
**[2:52:06]** like that  
**[2:52:08]** and you can now see we have our three  
**[2:52:10]** icons they are very far apart but don't  
**[2:52:12]** worry uh when we add more of them  
**[2:52:13]** they're gonna look much much better and  
**[2:52:15]** below that create a div with a class  
**[2:52:17]** name uh font Dash medium and text Dash  
**[2:52:22]** SM  
**[2:52:23]** like this so font Dash medium and text  
**[2:52:26]** Dash SM and inside of that you're just  
**[2:52:29]** gonna pass in the label like that and  
**[2:52:31]** great now we have the beach windmills  
**[2:52:33]** and modern great beautiful all right  
**[2:52:37]** and now I want to add  
**[2:52:40]** um something to happen once we click on  
**[2:52:42]** this category box right so once once we  
**[2:52:44]** click on this category box you might  
**[2:52:46]** have seen in the intro video that it  
**[2:52:48]** loads new listings but the way it does  
**[2:52:50]** that is by assigning a URL parameter  
**[2:52:52]** here so we can actually do that right  
**[2:52:54]** now we didn't have need to have any  
**[2:52:57]** um listening loading logic yet we just  
**[2:52:59]** want to test how it assigns things to  
**[2:53:01]** our URL great so in order to do that  
**[2:53:04]** we're gonna need to use our router and  
**[2:53:07]** our search params so let's go ahead and  
**[2:53:08]** add a router here so const router is  
**[2:53:11]** equal to use router which you can import  
**[2:53:14]** from next slash navigation not next  
**[2:53:16]** slash router but next slash navigation  
**[2:53:19]** and we're also going to need our parents  
**[2:53:21]** so for that we no longer use a  
**[2:53:23]** router.query we use conspirants is equal  
**[2:53:26]** to use search params which you can  
**[2:53:28]** import also from next slash navigation  
**[2:53:31]** so use router and use search params are  
**[2:53:33]** both from next navigation like that and  
**[2:53:35]** make sure you execute this hook great  
**[2:53:38]** and now let's add a const handle click  
**[2:53:41]** method which is a use callback which you  
**[2:53:43]** can import from react  
**[2:53:46]** so I have imported this use callback  
**[2:53:48]** from react right here  
**[2:53:51]** and first let's define the current query  
**[2:53:53]** select print query  
**[2:53:59]** is going to be an empty object and for  
**[2:54:01]** us to continue when you install one  
**[2:54:03]** package called query string so let's go  
**[2:54:05]** into our terminal right here let's shut  
**[2:54:07]** down the application and let's run npm  
**[2:54:10]** install query Dash string  
**[2:54:14]** great and let's go ahead and add that  
**[2:54:16]** here so import I'm going to use Qs  
**[2:54:20]** from  
**[2:54:21]** query Dash string right here if you want  
**[2:54:24]** to you can actually write query string  
**[2:54:26]** but I just think Qs is much shorter and  
**[2:54:29]** go ahead and run your application again  
**[2:54:31]** so make sure you run npm run Dev and  
**[2:54:33]** just refresh your localhost so you're  
**[2:54:35]** looking at the newest version all right  
**[2:54:37]** and now in this handle quick we can  
**[2:54:40]** continue to work and first things first  
**[2:54:42]** we want to check uh if we have parents  
**[2:54:45]** at all because params can be a type of  
**[2:54:48]** null as you can see so if params in this  
**[2:54:52]** handle click function in that case we're  
**[2:54:55]** going to add current query  
**[2:54:58]** to be equal to Qs dot parse arms to  
**[2:55:03]** string like that so we are basically  
**[2:55:06]** going to create an object out of all of  
**[2:55:09]** our current parameters uh in the future  
**[2:55:11]** we're going to have many parameters  
**[2:55:13]** because we're going to store a bunch of  
**[2:55:14]** things in our URL including uh the  
**[2:55:18]** search location the start and end date  
**[2:55:21]** of when we want to go on a vacation the  
**[2:55:24]** number of guests we want to bring the  
**[2:55:26]** number of rooms we are searching for all  
**[2:55:28]** that stuff so we need to make sure that  
**[2:55:30]** by clicking on one of these categories  
**[2:55:32]** we don't accidentally remove those  
**[2:55:35]** previous parameters we want to be able  
**[2:55:37]** to combine all kind of parameters great  
**[2:55:40]** and now what I want you to write further  
**[2:55:43]** is const updated query and give it an  
**[2:55:47]** option of any for now  
**[2:55:50]** all right and inside of that what I want  
**[2:55:52]** you to write is spread current query and  
**[2:55:57]** just add category to be the current  
**[2:55:59]** label right so when we click on one of  
**[2:56:01]** these category boxes the current label  
**[2:56:04]** is going to be assigned as the category  
**[2:56:06]** param in our URL all right  
**[2:56:10]** and now that we've done that let's  
**[2:56:12]** actually check if perhaps uh the if we  
**[2:56:17]** already have selected Beach for the  
**[2:56:18]** category once I click on the beach again  
**[2:56:20]** I want it to remove all categories right  
**[2:56:24]** so we need to find a way to reset a  
**[2:56:26]** category uh once we selected it and the  
**[2:56:29]** way we do that is once I click on  
**[2:56:30]** Windows it's going to select windmills  
**[2:56:32]** but once I click again it's going to  
**[2:56:34]** remove them so in order to do that we  
**[2:56:37]** will do this check if params question  
**[2:56:40]** mark dot get  
**[2:56:41]** category is equal to label and in that  
**[2:56:46]** case all we're going to do is delete  
**[2:56:48]** updated query dot category like that so  
**[2:56:52]** if the category we click on has already  
**[2:56:55]** been selected in the URL that means we  
**[2:56:58]** want to reset it so we will remove it  
**[2:57:00]** from the newest query and all we have to  
**[2:57:02]** do then is write const URL is equal to  
**[2:57:06]** Qs that stringify URL and open options  
**[2:57:10]** like this write URL to be a slash  
**[2:57:14]** like this and the query is going to be  
**[2:57:17]** our updated  
**[2:57:19]** query like that and I want you to add  
**[2:57:23]** another option right here which is just  
**[2:57:25]** going to say skip now to be true like  
**[2:57:29]** that and now that we have generated this  
**[2:57:32]** URL with the newest query and this as  
**[2:57:35]** our path name and we have filtered out  
**[2:57:37]** all of the empty options what we have to  
**[2:57:40]** do is router that push and pass that URL  
**[2:57:44]** inside so it might seem a bit  
**[2:57:46]** complicated but when you uh separate the  
**[2:57:49]** logic it's not that much so first we  
**[2:57:51]** Define an empty query we look through  
**[2:57:53]** the current params and we parse them so  
**[2:57:56]** that they are an object and not a string  
**[2:57:58]** because by default parents to string is  
**[2:58:01]** a string of course so and then we spread  
**[2:58:04]** that current query and add the new  
**[2:58:06]** category in there then we check if the  
**[2:58:08]** new category is already selected and we  
**[2:58:11]** remove it from our updated query because  
**[2:58:13]** obviously we want to deselect it if we  
**[2:58:16]** were clicking on it again think of it  
**[2:58:17]** like a toggle on and off and then we  
**[2:58:19]** generate the URL string using query  
**[2:58:22]** string stringify URL where we pass our  
**[2:58:25]** path name which is always going to be a  
**[2:58:27]** slash and we just pass the newest query  
**[2:58:30]** which we have manipulated right here  
**[2:58:32]** above great and now don't forget to fill  
**[2:58:35]** your dependency array so we are missing  
**[2:58:37]** label parents let's see what else we're  
**[2:58:40]** missing and router like that  
**[2:58:43]** great and now we have to assign this  
**[2:58:46]** handle click function to this div right  
**[2:58:48]** here so just a little class name add on  
**[2:58:50]** click to be equal to handle click like  
**[2:58:54]** that great and now if you check if I  
**[2:58:56]** click on any of this modern or windmills  
**[2:58:59]** or Beach and check your localhost 3000  
**[2:59:02]** URL you should have a new ad category  
**[2:59:06]** equal to beach or windmills ad category  
**[2:59:09]** equals uh sorry question mark category  
**[2:59:11]** equals to windmills or modern question  
**[2:59:14]** mark category now equals to Modern  
**[2:59:15]** amazing amazing job and if you click  
**[2:59:18]** again it removes it that's exactly what  
**[2:59:21]** we wanted great and now let's add a way  
**[2:59:23]** that this category can actually read  
**[2:59:26]** from the URL and and show a selected  
**[2:59:30]** option of itself so for that we need to  
**[2:59:32]** go back into categories right here uh  
**[2:59:35]** and let's do that in a different way  
**[2:59:38]** here so what we're going to do is write  
**[2:59:40]** const parents is equal to use search  
**[2:59:42]** params again from next slash navigation  
**[2:59:46]** so right now we are working in the  
**[2:59:48]** categories component we have exited our  
**[2:59:50]** category box this is it for the category  
**[2:59:52]** box you can go back into components  
**[2:59:54]** navbar categories right here and use  
**[2:59:57]** this hook use search params here and  
**[3:00:00]** also uh trigger actually not don't  
**[3:00:02]** trigger anything uh you need to extract  
**[3:00:04]** the category so the way we can extract  
**[3:00:06]** category from these parents is const  
**[3:00:08]** category  
**[3:00:09]** is equal to param's question mark dot  
**[3:00:12]** get category like that great and now  
**[3:00:16]** let's also uh find a way to hide this  
**[3:00:19]** categories box because remember we want  
**[3:00:21]** to see these options like modern  
**[3:00:23]** windmills and beach only on the index  
**[3:00:25]** page we don't want to see that on our  
**[3:00:27]** favorites or on the actual page of a  
**[3:00:30]** single listing so we have to limit it so  
**[3:00:33]** we're going to do that using path name  
**[3:00:35]** constant name  
**[3:00:37]** is equal to use path name which you can  
**[3:00:41]** also import from next slash navigation  
**[3:00:44]** like that great and remember to execute  
**[3:00:47]** that hook as well and now I'm going to  
**[3:00:50]** add a constant const in this main page  
**[3:00:52]** it's going to be equal to path name  
**[3:00:56]** equal to slash just like that and if we  
**[3:01:00]** are not on the main page so if  
**[3:01:02]** exclamation point is main page we are  
**[3:01:04]** just going to return null like this  
**[3:01:07]** great and now in order to check whether  
**[3:01:09]** we have selected a specific category  
**[3:01:12]** we're going to use this params.cat  
**[3:01:13]** category constant which we have created  
**[3:01:15]** right here and I pass the description we  
**[3:01:18]** don't need description so we can replace  
**[3:01:20]** that with selected so instead of  
**[3:01:23]** description right select that right here  
**[3:01:25]** and the way we will notice if something  
**[3:01:27]** is selected or not we're going to  
**[3:01:29]** compare the current category pattern  
**[3:01:32]** is equal to item.label like that  
**[3:01:36]** great so you can see that my windmills  
**[3:01:38]** is now selected but if I click on Modern  
**[3:01:40]** in that case modern is selected if I  
**[3:01:43]** click on beach in that case Beach is  
**[3:01:44]** selected and if I click on which again  
**[3:01:46]** then everything is removed exactly what  
**[3:01:50]** we want great job and now it's time to  
**[3:01:53]** go back into categories and to add the  
**[3:01:56]** rest of our uh the rest of our  
**[3:01:59]** categories actually so make sure your  
**[3:02:01]** enough bar categories right here and we  
**[3:02:04]** do have a lot of this to add but don't  
**[3:02:05]** worry we're gonna do them together and  
**[3:02:08]** let's just start by copying this modern  
**[3:02:10]** right here and name this country  
**[3:02:15]** side like this and we're going to use uh  
**[3:02:18]** TB Mountain for that which you can  
**[3:02:20]** import from uh react Dash icons slash TV  
**[3:02:25]** so we already use TB Beach and now we're  
**[3:02:27]** going to use TB Mountain for Countryside  
**[3:02:29]** and we're going to add this description  
**[3:02:31]** to this property is in the countryside  
**[3:02:35]** like that great now let's add another  
**[3:02:38]** one and this one is going to be pools  
**[3:02:41]** and for that we're going to use the icon  
**[3:02:43]** TB  
**[3:02:44]** my bad you can use the icon TB pool  
**[3:02:47]** which you guessed it you can also import  
**[3:02:49]** from react Dash icons TB like that and  
**[3:02:52]** we're just going to say this property  
**[3:02:54]** has a pool like that  
**[3:02:58]** you can go ahead and copy that as well  
**[3:03:01]** and for that you can see how they are  
**[3:03:03]** just keep getting adding they just keep  
**[3:03:05]** getting added beautiful so after pools  
**[3:03:08]** we're gonna have islands and the icon  
**[3:03:10]** we're going to use is GI Island like  
**[3:03:13]** that and you can import that from react  
**[3:03:15]** Dash icon slash GI the same way we did  
**[3:03:17]** with windmill right here and which you  
**[3:03:20]** can say this property is on an island  
**[3:03:26]** like that all right let's copy and paste  
**[3:03:29]** this again  
**[3:03:30]** and let's create this one to be a lake  
**[3:03:33]** and the icon is going to have  
**[3:03:36]** is GI both pushing again from react Dash  
**[3:03:41]** icons slash GI right here and we're just  
**[3:03:45]** gonna say this property  
**[3:03:48]** is close to a lake  
**[3:03:52]** great let's copy this again  
**[3:03:57]** now after Lake our category is going to  
**[3:03:59]** be skiing and the icon we're going to  
**[3:04:02]** use is f8 Sting  
**[3:04:05]** like that and you can import that  
**[3:04:08]** from  
**[3:04:10]** react Dash icon slash fa  
**[3:04:14]** ith so fa skiing from react Dash icons  
**[3:04:17]** slash fa like that great and the  
**[3:04:20]** description is going to be this property  
**[3:04:22]** has scheme activities like that great  
**[3:04:27]** let's copy and paste that  
**[3:04:29]** now after skiing we're gonna have  
**[3:04:31]** castles and we're gonna use GI castle  
**[3:04:34]** for that and you can import it from  
**[3:04:36]** react Dash icons uh Slash GI so we have  
**[3:04:40]** a lot of this GI icons here so just make  
**[3:04:43]** sure your GI Castle is imported from  
**[3:04:45]** react Dash icons GI alright and this  
**[3:04:49]** property is in a  
**[3:04:52]** hassle is going to be the description of  
**[3:04:54]** that great after castles we're gonna  
**[3:04:57]** have camping and the item we're going to  
**[3:05:00]** use for camping is GI Forest Cam and  
**[3:05:04]** again you can also import that from  
**[3:05:06]** react Dash icons slash GI  
**[3:05:09]** and we're going to add the description  
**[3:05:10]** this property  
**[3:05:12]** as camping activities like that  
**[3:05:16]** activity  
**[3:05:18]** like that great  
**[3:05:20]** and then you're gonna copy that again  
**[3:05:22]** and we just have a few left so  
**[3:05:26]** after camping uh we're going to add  
**[3:05:28]** Arctic  
**[3:05:30]** and the icon is going to be the as snow  
**[3:05:33]** and you can import BS snow  
**[3:05:37]** so import bsno from react Dash icons  
**[3:05:42]** slash BS like that  
**[3:05:44]** all right  
**[3:05:46]** now copy the Arctic and let's add a cave  
**[3:05:50]** category now our cave is going to be GI  
**[3:05:53]** K entrance  
**[3:05:55]** so make sure you import GI cave entrance  
**[3:05:58]** again uh I'm just gonna collapse all of  
**[3:06:01]** this  
**[3:06:04]** so these are all of the icons we have so  
**[3:06:06]** from GI so GI cave entrance from react  
**[3:06:09]** icon slash GI is the newest one  
**[3:06:12]** all right  
**[3:06:13]** after cave we're gonna have desert and  
**[3:06:18]** the icon is going to be GI Cactus again  
**[3:06:21]** we're gonna add GI cactus from react  
**[3:06:25]** Dash icons GI  
**[3:06:27]** and let's just fix the description for  
**[3:06:29]** cave so description is going to be this  
**[3:06:31]** property is in a cave like that  
**[3:06:35]** and for Desert is going to be this  
**[3:06:36]** property  
**[3:06:38]** is in that desert  
**[3:06:40]** like that all right and let's copy and  
**[3:06:42]** paste the desert and after desert our  
**[3:06:45]** category is going to be Burns and just  
**[3:06:47]** one more left after that so use GI Barn  
**[3:06:50]** icon for that again GI Barn from react  
**[3:06:53]** Dash icons GI all right and just say  
**[3:06:57]** this property is in the barn like that  
**[3:07:02]** and the last one is going to be Lux and  
**[3:07:05]** the icon we're going to use is IO  
**[3:07:07]** diamond for that and you can import IO  
**[3:07:11]** diamond from  
**[3:07:14]** import IO diamond from react  
**[3:07:18]** Dash iTunes slash IO like that  
**[3:07:23]** slash io5 my apologies so react Dash  
**[3:07:26]** icons slash io5 and that's how you can  
**[3:07:30]** get the i o Diamond icon right here all  
**[3:07:33]** right save that and we're just gonna say  
**[3:07:36]** this property is luxurious like that  
**[3:07:39]** great and now we have a lot of uh  
**[3:07:43]** categories here great this is going to  
**[3:07:45]** be great because we can create a lot of  
**[3:07:48]** listings with a bunch of different  
**[3:07:49]** categories and you can see how it looks  
**[3:07:51]** even on a large screen it does not look  
**[3:07:53]** bad amazing and you can try on any of  
**[3:07:56]** those and you can see how each of them  
**[3:07:58]** gets selected because of the URL control  
**[3:08:00]** and you can select in one of them again  
**[3:08:02]** to see how everything gets cleared great  
**[3:08:05]** and on smaller devices you can see uh  
**[3:08:08]** how we can actually scroll inside all  
**[3:08:11]** right and before we move on I just want  
**[3:08:14]** to add a couple of things so go ahead  
**[3:08:16]** and close everything and first I want to  
**[3:08:18]** address something from the last part of  
**[3:08:20]** the tutorial in the login model so let's  
**[3:08:22]** go in in the app components models login  
**[3:08:26]** model right here and I made a mistake  
**[3:08:28]** here so when we created default values  
**[3:08:31]** for this let me just open login models  
**[3:08:33]** so it's clear what we're talking about  
**[3:08:35]** we have email and password field right  
**[3:08:37]** here but in our default values I all I  
**[3:08:40]** use name and password so why does this  
**[3:08:43]** work why are we not getting an error  
**[3:08:44]** well it does not matter what we write in  
**[3:08:47]** our default values right because we are  
**[3:08:50]** using an input here which has an ID of  
**[3:08:53]** email so no matter if the default value  
**[3:08:56]** is name what gets sent in this assign in  
**[3:09:00]** function is actually what's triggered in  
**[3:09:03]** the input and in our case that is email  
**[3:09:06]** and password so that's why this was  
**[3:09:08]** working even if I defined the name here  
**[3:09:10]** so just to make this proper I'm going to  
**[3:09:13]** rename this to email so in login model  
**[3:09:16]** default values should be email and  
**[3:09:18]** password it isn't going to change  
**[3:09:20]** absolutely anything and your code would  
**[3:09:21]** work even if you have name here or  
**[3:09:24]** whatever you want but let's just keep  
**[3:09:25]** things correct and do that and I'm just  
**[3:09:28]** gonna test  
**[3:09:30]** with my created account  
**[3:09:34]** and you can see that it works and I am  
**[3:09:36]** now logged in great and just before we  
**[3:09:39]** move on I want to add another option to  
**[3:09:42]** reset these categories right so right  
**[3:09:44]** now the only option to clean the  
**[3:09:45]** category is by clicking on the category  
**[3:09:47]** again but I want to add one universal  
**[3:09:50]** way and that will be by clicking on the  
**[3:09:52]** Airbnb logo right now that does nothing  
**[3:09:54]** so let's go ahead and let's go into app  
**[3:09:57]** components navbar logo right here and  
**[3:10:01]** here we have the unused router from next  
**[3:10:04]** slash navigation so let's just add on  
**[3:10:06]** click on this image and write an arrow  
**[3:10:09]** function rather that push and it's just  
**[3:10:12]** going to push to an empty slash function  
**[3:10:15]** great so now if you select camping for  
**[3:10:19]** example you can see your url should have  
**[3:10:21]** a question mark category equal to  
**[3:10:23]** camping and if you click on Airbnb  
**[3:10:25]** everything should reset amazing amazing  
**[3:10:28]** job we are now ready to start working on  
**[3:10:31]** our rent model which will be accessed  
**[3:10:33]** from this this button or this button  
**[3:10:36]** right here and then we will be able to  
**[3:10:39]** finally create our first listing  
**[3:10:41]** and before we wrap this up I just want  
**[3:10:44]** to make sure that we add use client to  
**[3:10:47]** our newly created components so let's go  
**[3:10:50]** and close everything and we have a  
**[3:10:52]** couple of new components so we have the  
**[3:10:55]** categories right here so go into  
**[3:10:57]** categories and just write  
**[3:11:00]** use client right here at the top  
**[3:11:04]** and then go into category box and write  
**[3:11:08]** use client at the top as well  
**[3:11:11]** the reason it was working I think is  
**[3:11:14]** because we use category box and  
**[3:11:17]** categories inside of client uh parents  
**[3:11:20]** so I think that makes them client as  
**[3:11:23]** well but just to be sure I'm not 100  
**[3:11:26]** sure how the new app router works I  
**[3:11:28]** suggest that you add use client to  
**[3:11:30]** category box and use client to  
**[3:11:32]** categories as well great job  
**[3:11:35]** so let's continue by creating our rent  
**[3:11:38]** model which will be triggered using this  
**[3:11:40]** Airbnb your home button or Airbnb my  
**[3:11:43]** home right here in the user menu so uh  
**[3:11:47]** before we get on to that I just want to  
**[3:11:49]** bring your attention that we still have  
**[3:11:51]** some unfinished things in the login and  
**[3:11:54]** registration model which I just want to  
**[3:11:55]** wrap up so once we click login if we  
**[3:11:58]** click on already have an account you can  
**[3:12:00]** see that our login model asks us to log  
**[3:12:03]** in again so we have to fix that so let's  
**[3:12:05]** wrap everything up and let's go into app  
**[3:12:08]** components models and login model right  
**[3:12:11]** here and you can see we have our  
**[3:12:13]** register model and our login model here  
**[3:12:15]** so I will just separate this like that  
**[3:12:18]** and let's go into our further content  
**[3:12:22]** right here and let's change this message  
**[3:12:24]** for the login model so make sure you're  
**[3:12:26]** in your login model right here and uh  
**[3:12:29]** instead of already have an account the  
**[3:12:32]** question we want to ask on the login  
**[3:12:33]** model is first time I'm using Airbnb  
**[3:12:37]** question mark  
**[3:12:39]** and now you can see that this question  
**[3:12:41]** changed and instead of offering the  
**[3:12:42]** users to log in we want to offer the  
**[3:12:44]** user  
**[3:12:45]** um to create an account like that  
**[3:12:49]** great so now we have the question the  
**[3:12:51]** first time using Airbnb create an  
**[3:12:53]** account and instead of uh triggering the  
**[3:12:56]** register model to close we're going to  
**[3:12:57]** create a toggle function here so just  
**[3:13:00]** above the body content here let's go  
**[3:13:02]** ahead and let's write const toggle and  
**[3:13:06]** it's going to be a used callback method  
**[3:13:08]** which we already have imported from  
**[3:13:10]** react right here and what we're going to  
**[3:13:13]** do is we're going to shut down the login  
**[3:13:15]** model and open the register model so  
**[3:13:17]** let's go ahead and write a login model  
**[3:13:20]** dot on close and register model dot on  
**[3:13:24]** open like that and let's just pass both  
**[3:13:27]** login model and register model in  
**[3:13:31]** dependency array of our use callback  
**[3:13:33]** right here and then we can use this  
**[3:13:35]** toggle function and pass it  
**[3:13:38]** here instead of a register model on  
**[3:13:41]** close in our create an account  
**[3:13:43]** underlined text like that  
**[3:13:47]** and now if you click create an account  
**[3:13:48]** you can see that our login model closes  
**[3:13:50]** and our register model opens and we want  
**[3:13:52]** to do the exact same thing in the  
**[3:13:54]** register model so you can go ahead and  
**[3:13:56]** copy this toggle function that we  
**[3:13:58]** created right here and let's go into  
**[3:14:00]** models register model right here and  
**[3:14:03]** we're going to paste it uh just below on  
**[3:14:05]** submit and above body content and  
**[3:14:07]** instead of closing the login model we're  
**[3:14:10]** going to close the register model here  
**[3:14:12]** and we are going to open the login model  
**[3:14:15]** now you probably notice we have this red  
**[3:14:17]** underline saying that login model does  
**[3:14:19]** not exist and that's because we never  
**[3:14:20]** added it so let's go right here and  
**[3:14:22]** write const login model is equal to use  
**[3:14:25]** login model write that and I will just  
**[3:14:28]** put the Imports together so it's easier  
**[3:14:31]** for you to know this world previous  
**[3:14:33]** great and now if I try on register and  
**[3:14:36]** click login well something's wrong let's  
**[3:14:39]** just refresh to make sure everything uh  
**[3:14:41]** we know what is wrong well we added the  
**[3:14:43]** toggle method right here but we never  
**[3:14:45]** added it to the actual login clickable  
**[3:14:49]** div right here so let's go into our  
**[3:14:51]** footer  
**[3:14:52]** and where we ask already have an account  
**[3:14:55]** instead of on click register model on  
**[3:14:57]** close we're going to call toggle like  
**[3:14:59]** that and now if I click on login you can  
**[3:15:02]** see that the register model closes and  
**[3:15:03]** login model opens and vice versa on the  
**[3:15:06]** login great I'm pretty sure that is it  
**[3:15:08]** for our Authentication  
**[3:15:11]** and now you want to make sure that uh  
**[3:15:14]** once we click on this Airbnb or home  
**[3:15:16]** actually we want to make sure that we  
**[3:15:17]** are logged in so let's go ahead and  
**[3:15:19]** let's do that in our  
**[3:15:21]** navbar right here so let's go into  
**[3:15:23]** components navbar and let's go into  
**[3:15:28]** user menu right here which actually has  
**[3:15:31]** the current user and we're going to pass  
**[3:15:34]** a function to this empty on click that  
**[3:15:37]** we have and we're going to call that  
**[3:15:38]** function const on rent like this use  
**[3:15:42]** callback  
**[3:15:43]** which we already have imported from  
**[3:15:45]** react and we're going to check if we  
**[3:15:47]** have the current user so if  
**[3:15:49]** there isn't a current user uh we're  
**[3:15:52]** gonna call the login model that on open  
**[3:15:55]** like that  
**[3:15:57]** and just make sure you return this so it  
**[3:16:00]** breaks the other part of the code right  
**[3:16:02]** so if you just write it like this then  
**[3:16:05]** we're going to continue and execute the  
**[3:16:07]** other part of the code that we don't  
**[3:16:08]** want that to happen if we notice that  
**[3:16:10]** there is no current user we want to  
**[3:16:12]** return this and open the login model and  
**[3:16:15]** otherwise I'm just going to write a  
**[3:16:16]** comment here open rent model which we  
**[3:16:19]** will do in just a second and make sure  
**[3:16:21]** you pass the current user and login  
**[3:16:24]** model in the dependency array of this  
**[3:16:26]** use callback and now let's use this on  
**[3:16:28]** rent function right here and replace  
**[3:16:29]** this empty function which says Airbnb  
**[3:16:32]** your home like that and now since I'm  
**[3:16:35]** logged out if I click Airbnb at home you  
**[3:16:37]** can see that I'm triggered with the  
**[3:16:38]** login right here so I'm going to log in  
**[3:16:42]** here  
**[3:16:42]** and we're going to start creating our  
**[3:16:45]** rent model so now if I click nothing  
**[3:16:48]** happens because well we just added the  
**[3:16:50]** comment open rent model so let's go  
**[3:16:52]** ahead and let's go into our hooks  
**[3:16:56]** and let's just copy login model and  
**[3:16:59]** let's rename this hook to use rent model  
**[3:17:02]** like that and just just as always let's  
**[3:17:05]** rename login model to rent model like  
**[3:17:09]** that so everything else is exactly the  
**[3:17:10]** same the control is is open own open and  
**[3:17:13]** on close like that great and now I'm  
**[3:17:16]** gonna close everything and I'm gonna go  
**[3:17:17]** into components models and I'm going to  
**[3:17:20]** create a new file  
**[3:17:22]** rentmodel.dsx right at and I'm just  
**[3:17:24]** going to name it rent model like that  
**[3:17:28]** um and all it's going to return is a  
**[3:17:31]** model  
**[3:17:32]** which you can of course import  
**[3:17:35]** from dot slash model like that and let's  
**[3:17:39]** give it a specific title so  
**[3:17:43]** title can be Airbnb  
**[3:17:47]** your home like that uh now our model is  
**[3:17:52]** missing a couple of stuff like is open  
**[3:17:55]** so let's just add that to the rent model  
**[3:18:00]** is open like that and for that we need  
**[3:18:02]** to import models all right constant  
**[3:18:04]** model is equal to use rent model from  
**[3:18:07]** slash app slash hooks use rent model  
**[3:18:10]** because we just created that here in the  
**[3:18:13]** hooks user and model make sure you  
**[3:18:14]** export the user and model all right and  
**[3:18:17]** now that we have the controls for the  
**[3:18:19]** user and model  
**[3:18:20]** uh we can safely control it uh like that  
**[3:18:24]** and we're gonna add on close which is  
**[3:18:26]** rent model dot on close and we're gonna  
**[3:18:29]** add on submit which is rent model on  
**[3:18:32]** submit uh like that sorry uh on close  
**[3:18:36]** again  
**[3:18:37]** let's see what else do we have in  
**[3:18:38]** required we have action label action  
**[3:18:41]** label is just going to be submit for now  
**[3:18:43]** like that uh and now we're still not  
**[3:18:46]** seeing anything here so let's go ahead  
**[3:18:48]** and let's go into our uh layout.vsx and  
**[3:18:52]** where we added login model and register  
**[3:18:55]** model we now want to add our rent model  
**[3:18:57]** as well which you can import from dot  
**[3:19:00]** slash components slash models print  
**[3:19:01]** model let's just keep our models  
**[3:19:04]** together like this  
**[3:19:06]** all right uh and now what I want to do  
**[3:19:09]** is I want to go back into user menu  
**[3:19:11]** component  
**[3:19:13]** uh yeah oh we have a mistake here so we  
**[3:19:16]** have not named our rent model a client  
**[3:19:19]** component and since it's using a hook it  
**[3:19:22]** needs to be a client component so just  
**[3:19:24]** write used client on the top of your  
**[3:19:26]** rent model like that great and now the  
**[3:19:29]** error is gone and now let's go back into  
**[3:19:33]** navbar user menu  
**[3:19:35]** and instead of this comment open rent  
**[3:19:37]** model we're actually going to open the  
**[3:19:39]** rank model so for that we need to add  
**[3:19:41]** the hook here constant model is equal to  
**[3:19:44]** use rent model like that which you can  
**[3:19:47]** import from slash app slash hooks use  
**[3:19:49]** rank model like that I'm just going to  
**[3:19:52]** add that here  
**[3:19:54]** I like to organize my stuff like this  
**[3:19:56]** all right and then we're going to use  
**[3:19:59]** this rent model to replace this comment  
**[3:20:02]** right here rank model on open like that  
**[3:20:06]** and just added the dependency print  
**[3:20:08]** model like this great and now if you  
**[3:20:11]** click Airbnb or home you can see we have  
**[3:20:13]** this new model and we can close it very  
**[3:20:16]** very nice and we also want to make sure  
**[3:20:18]** to add it to this option Airbnb my home  
**[3:20:20]** right here so let's scroll all the way  
**[3:20:22]** down where we have this current user  
**[3:20:25]** conditional and Airbnb my home is just  
**[3:20:29]** gonna going to trigger rent model on  
**[3:20:32]** open like that  
**[3:20:34]** so now we can both open it using this  
**[3:20:36]** button and we can open it using the user  
**[3:20:39]** menu right here excellent all right  
**[3:20:42]** now let's go back into our rent model so  
**[3:20:46]** go back into app components model rent  
**[3:20:48]** model right here and first I think I  
**[3:20:51]** want to do is I want to create an email  
**[3:20:53]** NM for our steps because our rent model  
**[3:20:55]** is going to have a couple of steps first  
**[3:20:57]** we're going to select the category then  
**[3:20:58]** we're going to select the location then  
**[3:21:00]** we're going to upload maybe some images  
**[3:21:01]** we're going to select the number of  
**[3:21:03]** rooms the number of guests the number of  
**[3:21:05]** bathrooms that our listing has and then  
**[3:21:07]** we're going to add some title and  
**[3:21:08]** description for it so let's go ahead and  
**[3:21:10]** let's write the steps so and steps  
**[3:21:14]** and you can just open an object and  
**[3:21:16]** first one is going to be category so  
**[3:21:18]** we're going to map that to zero second  
**[3:21:21]** one is going to be location so we will  
**[3:21:22]** map that to one info is going to be the  
**[3:21:25]** third one uh images is going to be the  
**[3:21:28]** fourth one description  
**[3:21:30]** is going to be the fifth one and price  
**[3:21:33]** is going to be the final and the sixth  
**[3:21:35]** one so my bad the price is equal to  
**[3:21:38]** number five so make sure category is  
**[3:21:40]** zero location is one info is two images  
**[3:21:43]** is three description is four and price  
**[3:21:45]** is five uh a great great job  
**[3:21:49]** all right and now let's add the control  
**[3:21:51]** for these steps so go ahead and write  
**[3:21:53]** cons step set step  
**[3:21:57]** is equal to use State and the default is  
**[3:22:01]** going to be steps dot category so this  
**[3:22:04]** is going to default to zero and you can  
**[3:22:06]** import your state from react go ahead  
**[3:22:09]** and import that  
**[3:22:11]** like that okay and now that we have that  
**[3:22:14]** let's create our functions uh which will  
**[3:22:18]** go backwards or forwards so const on  
**[3:22:21]** back  
**[3:22:23]** you can just open a function like this  
**[3:22:25]** and write set step value  
**[3:22:28]** all it's going to do on back is value  
**[3:22:30]** minus one  
**[3:22:32]** so whenever we click on back we're just  
**[3:22:34]** gonna go minus one  
**[3:22:36]** and const on next  
**[3:22:39]** is going to be also a very simple  
**[3:22:41]** function we're just going to take the  
**[3:22:42]** current value and just return well you  
**[3:22:45]** can already guess Value Plus one like  
**[3:22:47]** that all right  
**[3:22:49]** great so we have the on next here and  
**[3:22:51]** now let's write uh our action labels  
**[3:22:54]** which we have hard coded here but it's  
**[3:22:56]** actually going to be different so we're  
**[3:22:58]** going to have an action label and we're  
**[3:22:59]** also going to have a secondary action  
**[3:23:01]** label so we're going to write some  
**[3:23:02]** constants for that so const action label  
**[3:23:05]** is equal to use memo  
**[3:23:09]** foreign  
**[3:23:11]** we're gonna check if the step is equal  
**[3:23:14]** to steps dot price so if we're on the  
**[3:23:17]** last step because you can see step price  
**[3:23:20]** is our last step which means that user  
**[3:23:22]** has filled everything before that uh in  
**[3:23:24]** that case we're going to return uh  
**[3:23:26]** create because we want to say the user  
**[3:23:28]** hey create this otherwise we're going to  
**[3:23:30]** return it next because there is  
**[3:23:32]** additional steps following and make sure  
**[3:23:34]** you add step to the dependency array  
**[3:23:36]** here great and you're also going to  
**[3:23:39]** write cons secondary action label which  
**[3:23:42]** is also use memo  
**[3:23:47]** and it's also going to use step inside  
**[3:23:49]** you can already write that and first  
**[3:23:51]** thing we're going to check if if step is  
**[3:23:53]** equal to steps dot category so if we are  
**[3:23:57]** on the first step then there is no back  
**[3:24:00]** button so we can just return undefined  
**[3:24:02]** and otherwise we can return it back  
**[3:24:05]** right great  
**[3:24:08]** uh and now let's just apply those so  
**[3:24:12]** let's go right here and change the  
**[3:24:15]** action label uh to action label  
**[3:24:19]** and let's add secondary action  
**[3:24:23]** label to be secondary action label  
**[3:24:28]** great and now let's add secondary action  
**[3:24:31]** to check whether we are on category so  
**[3:24:35]** step is identical to steps.category  
**[3:24:40]** so if that is true then the secondary  
**[3:24:43]** action is undefined and otherwise it's  
**[3:24:45]** on back  
**[3:24:46]** so secondary action we're going to check  
**[3:24:49]** if we're on the first step and then  
**[3:24:51]** we're gonna make sure that the secondary  
**[3:24:53]** action does not exist because there is  
**[3:24:54]** nothing to offer the user and otherwise  
**[3:24:56]** we will offer on back like that great  
**[3:25:00]** and now let's actually keep this open so  
**[3:25:02]** you can see how this looks  
**[3:25:05]** um great and now let's create our body  
**[3:25:07]** content here so we're gonna have our  
**[3:25:10]** body content be dynamic depending on the  
**[3:25:12]** step that we are on so instead of const  
**[3:25:15]** body content we're going to write let by  
**[3:25:17]** the content because it's going to be a  
**[3:25:18]** changeable variable great and inside of  
**[3:25:21]** that let's write a div and let's write  
**[3:25:23]** class name is equal to Plex Flex Dash  
**[3:25:26]** call gap-8  
**[3:25:28]** and inside of that add a heading which  
**[3:25:31]** you can import from dot dot slash  
**[3:25:33]** heading which we already created in some  
**[3:25:35]** of the previous parts  
**[3:25:37]** and let's give it a title of which of  
**[3:25:40]** these best describes your place question  
**[3:25:44]** mark and subtitle of pick a category  
**[3:25:49]** like that  
**[3:25:51]** uh and let's add this body content to  
**[3:25:54]** body  
**[3:25:55]** in the model like that great and now  
**[3:25:57]** because we because we are on the step  
**[3:25:59]** one uh our body content is uh this  
**[3:26:03]** heading right here great  
**[3:26:05]** uh and let's add a div here  
**[3:26:09]** which is actually going to be a grid so  
**[3:26:12]** last name  
**[3:26:14]** is going to be grid  
**[3:26:16]** grid Dash called slash one and the grid  
**[3:26:21]** Dash course Dash two Gap Dash three max  
**[3:26:25]** Dash H dash 50 the H overflow y Auto  
**[3:26:32]** like that  
**[3:26:34]** and what we're gonna do inside of that  
**[3:26:36]** div is we're going to map our categories  
**[3:26:40]** so let's go ahead and write categories  
**[3:26:44]** like this which you can import uh so  
**[3:26:46]** make sure you import the lowercase  
**[3:26:48]** categories from dot dot slash navbar  
**[3:26:50]** categories I'm going to explain what  
**[3:26:52]** that is so your input should look like  
**[3:26:54]** this so you should import destructed  
**[3:26:57]** constant categories from navbar  
**[3:26:59]** categories component why does this work  
**[3:27:01]** well remember in this component we have  
**[3:27:03]** this array of categories where we added  
**[3:27:06]** the icons and descriptions so just make  
**[3:27:07]** sure you export that constant so it does  
**[3:27:10]** not import your categories component  
**[3:27:13]** which is the wrong thing we do not want  
**[3:27:14]** that we just want to reuse all of these  
**[3:27:17]** options here so make sure you have  
**[3:27:19]** export cons categories so you can import  
**[3:27:21]** that array like this and then you can  
**[3:27:23]** use that array to map over items so go  
**[3:27:27]** ahead and write that map item  
**[3:27:30]** and for now what we can do uh let's just  
**[3:27:33]** open like this and let's write a div  
**[3:27:35]** inside  
**[3:27:40]** oh my bad okay so we have a div here uh  
**[3:27:44]** let's give it a key of item.label and a  
**[3:27:47]** class name or call Dash span dash one  
**[3:27:50]** like that and for now let's just write  
**[3:27:53]** item.label  
**[3:27:55]** great and you can see that we now have a  
**[3:27:57]** list of our categories here again if  
**[3:27:59]** it's not working for you uh make sure  
**[3:28:02]** your import looks like this and make  
**[3:28:04]** sure your uh Slash nav bar slash  
**[3:28:06]** categories component which is located so  
**[3:28:08]** in components navbar categories right  
**[3:28:11]** here make sure you export const  
**[3:28:13]** categories array here great uh and now  
**[3:28:17]** uh because we have that we're gonna have  
**[3:28:20]** to create a new component called  
**[3:28:22]** category input so let's go ahead and  
**[3:28:25]** let's replace this with category input  
**[3:28:27]** this item.label so category input which  
**[3:28:31]** is a cell closing tag it does not exist  
**[3:28:33]** yet but we're going to create it and for  
**[3:28:36]** on click you can just pass an empty  
**[3:28:38]** function for now  
**[3:28:40]** uh for selected  
**[3:28:42]** you can just say pause for now  
**[3:28:45]** label is going to be item.label  
**[3:28:49]** and icon is going to be item dot icon  
**[3:28:52]** like that  
**[3:28:53]** uh great now we get an error because  
**[3:28:55]** category input does not exist so let's  
**[3:28:58]** go into our components and since it is a  
**[3:29:00]** category input let's create it in our  
**[3:29:02]** inputs so new file category input that's  
**[3:29:05]** vsx like that let's write sfc category  
**[3:29:09]** input  
**[3:29:11]** and just return an empty div for now and  
**[3:29:13]** go back into your rent model and just  
**[3:29:15]** import category input from dot dot slash  
**[3:29:18]** inputs category input and save the file  
**[3:29:22]** great so now the error is gone and let's  
**[3:29:25]** go ahead and let's first things first  
**[3:29:27]** Define this component as use client  
**[3:29:30]** because we're going to use some hooks  
**[3:29:31]** here uh and now let's write the  
**[3:29:33]** interface interface category box sorry  
**[3:29:36]** category into props  
**[3:29:39]** uh it's gonna have an icon of Icon type  
**[3:29:42]** which you can import from a react Dash  
**[3:29:45]** icons right it's going to have a label  
**[3:29:48]** which is a string it's going to have  
**[3:29:50]** selected which is an optional Boolean  
**[3:29:53]** it's going to have on click which  
**[3:29:55]** accepts a value which is a string and  
**[3:29:58]** returns a void like that and make sure  
**[3:30:01]** you attach those props to this component  
**[3:30:03]** so category input props and just extract  
**[3:30:07]** all of those so icon which you can  
**[3:30:10]** already remap to Capital item like that  
**[3:30:13]** because we're going to use it as a  
**[3:30:14]** component label selected and on click  
**[3:30:17]** like that great  
**[3:30:19]** uh and now let's write our div classes  
**[3:30:23]** here and you can actually open the rent  
**[3:30:25]** model just so you can see what you're  
**[3:30:27]** working with here great so  
**[3:30:30]** uh on click  
**[3:30:32]** is going to be an arrow function which  
**[3:30:35]** goes on click and passes in the label  
**[3:30:37]** like that  
**[3:30:39]** last name  
**[3:30:40]** is going to be a template little string  
**[3:30:43]** like this because we're going to be  
**[3:30:45]** using some conditional classes here and  
**[3:30:47]** go ahead and write some static ones  
**[3:30:49]** first so rounded Dash XL border Dash 2  
**[3:30:53]** e-4 Flex Black slash all Gap Dash three  
**[3:30:58]** hover border Dash black  
**[3:31:02]** transition cursor  
**[3:31:05]** Dash pointer and now we're going to do  
**[3:31:08]** the conditional selected  
**[3:31:10]** border Dash black otherwise it's going  
**[3:31:13]** to be border Dash neutral Dash 200 great  
**[3:31:18]** and you can see how we have this little  
**[3:31:20]** tabs right here and we automatically  
**[3:31:22]** have our selected uh uh hover here sorry  
**[3:31:26]** not not selected style we have our hover  
**[3:31:29]** style here great and inside of that  
**[3:31:32]** we're going to add this icon you don't  
**[3:31:34]** have to import that from anywhere  
**[3:31:36]** because we are using it right here as an  
**[3:31:38]** alias for our icon which we pass from  
**[3:31:40]** the categories array and icon is going  
**[3:31:42]** to have a size of 30. now you can see  
**[3:31:46]** now we have all of our categories here  
**[3:31:47]** great beautiful and let's add another  
**[3:31:50]** div here which is just gonna write this  
**[3:31:52]** label here and to make it look a little  
**[3:31:54]** bit better just write class name on semi  
**[3:31:57]** old  
**[3:31:58]** like that  
**[3:32:01]** great and now we have our categories and  
**[3:32:04]** you can also collapse this to see how it  
**[3:32:06]** looks on mobile  
**[3:32:08]** and you can see it's completely  
**[3:32:10]** functional on mobile as well  
**[3:32:12]** all right uh so make sure you export  
**[3:32:15]** this category input here I mean if  
**[3:32:17]** you're already seeing it then obviously  
**[3:32:19]** everything is working uh just fine great  
**[3:32:23]** and before we move on I just want to  
**[3:32:25]** connect the option of this select into  
**[3:32:29]** our form so in order to do that let's go  
**[3:32:32]** back into rent model right here let's go  
**[3:32:35]** to the top  
**[3:32:36]** and we're gonna have to initialize our  
**[3:32:39]** form the same way we did in the login  
**[3:32:41]** and register model so const and we're  
**[3:32:43]** gonna extract register handle submit set  
**[3:32:47]** value watch form state which destructs  
**[3:32:51]** uh errors like this and reset like that  
**[3:32:55]** and you're gonna get that from use form  
**[3:32:58]** which you can import from react Dash  
**[3:33:00]** hook Dash form great  
**[3:33:03]** and use form is going to work with field  
**[3:33:06]** values like this  
**[3:33:08]** so make sure you add filled values  
**[3:33:10]** inside these pointy brackets and you can  
**[3:33:12]** import field values from a react hook  
**[3:33:14]** form as well and open a object like this  
**[3:33:18]** so open a function and open an object  
**[3:33:20]** inside and we're going to write default  
**[3:33:22]** values to this form for the rent model  
**[3:33:25]** so we're going to have a category which  
**[3:33:27]** by default is empty we're going to have  
**[3:33:29]** a location which is going to be an  
**[3:33:30]** object so we're going to write null  
**[3:33:32]** we're going to have the guest count  
**[3:33:34]** which by default is going to be one room  
**[3:33:36]** count which is going to be also one  
**[3:33:38]** bathroom count as well image source but  
**[3:33:43]** I write SRC and make sure you write SRC  
**[3:33:46]** as well because that's what we named it  
**[3:33:47]** in the database in the Prisma schema so  
**[3:33:49]** just to avoid any problems or you can go  
**[3:33:51]** and check your Prisma schema uh right  
**[3:33:54]** here in Prisma  
**[3:33:56]** schema check your listing so we are  
**[3:33:58]** building a form to create this listing  
**[3:34:00]** and just check if you're using image  
**[3:34:01]** source make sure you pass the image  
**[3:34:03]** source as well to save yourself any  
**[3:34:04]** problems uh price is also going to be  
**[3:34:06]** one initially title is going to be an  
**[3:34:09]** empty string and description is going to  
**[3:34:12]** be an empty string as well great  
**[3:34:15]** uh now if you remember from our register  
**[3:34:18]** or login model we would usually pass  
**[3:34:20]** this register extracted uh constant into  
**[3:34:23]** our input and that would make it work  
**[3:34:26]** and it would just magically be connected  
**[3:34:27]** to the form but because in our case we  
**[3:34:30]** created this custom category input we  
**[3:34:33]** have to create a workaround so first  
**[3:34:36]** things first we have to create a way to  
**[3:34:38]** watch our category uh value so let's go  
**[3:34:42]** ahead here and just write cons category  
**[3:34:44]** is equal watch  
**[3:34:46]** and in parenthesis here right category  
**[3:34:49]** like that  
**[3:34:51]** so uh make sure you just write category  
**[3:34:54]** here category here category here and  
**[3:34:55]** this watch is exported from this useful  
**[3:34:59]** it's distracted from this use form hook  
**[3:35:01]** right here great uh and now what we have  
**[3:35:04]** to create is a custom set value so we  
**[3:35:07]** have this set value right here so you  
**[3:35:08]** might be thinking oh well I just  
**[3:35:10]** assigned this on click to the set value  
**[3:35:12]** but in react form hook set value by  
**[3:35:15]** default it does set the value but it's  
**[3:35:17]** not it does not re-render the page so we  
**[3:35:20]** have to motivate a little bit so go  
**[3:35:21]** ahead and write const set custom value  
**[3:35:23]** is equal to a function which accepts IV  
**[3:35:27]** as a string and value as any because  
**[3:35:30]** we're going to work in with a lot of  
**[3:35:32]** values here and then we can just call  
**[3:35:35]** this set value from use form so set  
**[3:35:37]** value is going to accept an ID and value  
**[3:35:40]** and open the third parameter which are  
**[3:35:42]** going to be options and these options  
**[3:35:44]** are going to be showed dirty true should  
**[3:35:47]** touch true and should validate true so  
**[3:35:50]** make sure you you have should dirty  
**[3:35:52]** sheet touch and should validate should  
**[3:35:54]** validate is definitely the most  
**[3:35:56]** important one so make sure you add  
**[3:35:58]** should validate uh to be true uh okay  
**[3:36:02]** and I'm going to use this set custom  
**[3:36:04]** value here and we're going to modify  
**[3:36:07]** that  
**[3:36:08]** in our category input so go right here  
**[3:36:10]** to the bottom and here on click we're  
**[3:36:13]** going to extract the category like this  
**[3:36:16]** and we're going to call uh set custom  
**[3:36:20]** value we're gonna pass uh the ID which  
**[3:36:25]** is category and then pass sorry the  
**[3:36:28]** category which we extracted here okay so  
**[3:36:30]** I will just collapse this like that so  
**[3:36:32]** on click our category accepts a category  
**[3:36:35]** which is a string and then we call set  
**[3:36:37]** custom value which remember first  
**[3:36:39]** accepts the ID and then accepts the  
**[3:36:41]** value so we have to Define what is the  
**[3:36:43]** ID of this input the ID of this input is  
**[3:36:47]** category great  
**[3:36:48]** and then what I want to do is this  
**[3:36:52]** option selected we have to modify it so  
**[3:36:54]** instead of false it's going to be  
**[3:36:56]** category  
**[3:36:58]** equals item dot label like that so what  
**[3:37:02]** do we get this category from well we get  
**[3:37:04]** it from this constant watch category  
**[3:37:07]** like that  
**[3:37:08]** all right so now let's go ahead and  
**[3:37:10]** let's try and select Beach for example  
**[3:37:11]** and you can see that beach stays  
**[3:37:13]** selected if I try Islands then Islands  
**[3:37:15]** stay selected if I try pools then pools  
**[3:37:17]** stay selected barns desert Lux and  
**[3:37:21]** everything else great so we have  
**[3:37:22]** successfully connected this category in  
**[3:37:24]** component with the entire form and now  
**[3:37:27]** we will use that in our final submit  
**[3:37:30]** function to actually pass the proper  
**[3:37:32]** category great in the next part of the  
**[3:37:34]** tutorial we're going to create uh the  
**[3:37:36]** second step of this input which will  
**[3:37:39]** offer us to select a location great job  
**[3:37:44]** so in this part of the tutorial we're  
**[3:37:46]** going to create step two of our listing  
**[3:37:49]** creation form also known as rent model  
**[3:37:52]** for us in the code so our Step One is  
**[3:37:56]** the category input list right here which  
**[3:37:58]** we created in the last part of the  
**[3:38:00]** tutorial so now what we have to focus on  
**[3:38:02]** is this step two location so let's go  
**[3:38:06]** here where our body content is and let's  
**[3:38:09]** create an if Clause right here  
**[3:38:11]** if step  
**[3:38:13]** is equal  
**[3:38:15]** steps dot location  
**[3:38:18]** and instead of return we can now write  
**[3:38:20]** body content is equal and open through  
**[3:38:22]** indices here and let's just write that  
**[3:38:24]** div which is going to say location step  
**[3:38:26]** like that and now let's just replace  
**[3:38:29]** this on submit right here  
**[3:38:32]** uh with on next like that we defined  
**[3:38:36]** this on next here in the beginning which  
**[3:38:38]** just increases the step by one we're  
**[3:38:40]** gonna change this on submit later  
**[3:38:43]** um to actually uh uh submit form to our  
**[3:38:45]** post request but for now we can just  
**[3:38:47]** keep it to load the next step so once I  
**[3:38:50]** click next you can see that I am now on  
**[3:38:52]** location step and once I click back I am  
**[3:38:55]** back in my category so we can go next  
**[3:38:57]** and back great uh and now let's actually  
**[3:39:01]** write the code uh for our location so  
**[3:39:04]** inside of this div add a class name  
**[3:39:07]** which is equal to Plex Flex Dash call  
**[3:39:11]** gap-8  
**[3:39:12]** and inside of this we're going to write  
**[3:39:15]** a heading  
**[3:39:17]** which we already have imported here so  
**[3:39:20]** this heading is also used here  
**[3:39:24]** so let me give it a title of where is  
**[3:39:27]** your place located and a subtitle of  
**[3:39:32]** help yes find you  
**[3:39:35]** like that so now if we go to step two  
**[3:39:38]** you can see that we have this new  
**[3:39:40]** heading right here great and just to  
**[3:39:42]** confirm you can import heading from dot  
**[3:39:44]** dot slash heading right here at the top  
**[3:39:47]** all right now let's see what else we  
**[3:39:50]** have to add in this location step So  
**[3:39:53]** Below this we want to add an input to  
**[3:39:56]** select uh our location so let's go ahead  
**[3:39:58]** and write that that is going to be  
**[3:40:00]** called country  
**[3:40:03]** select like this  
**[3:40:06]** but for now it's not going to have any  
**[3:40:09]** values here and we're going to get an  
**[3:40:11]** error if we try and  
**[3:40:12]** save this file so let's go in components  
**[3:40:16]** inputs and create a new file called  
**[3:40:17]** country select dot PSX like that and  
**[3:40:22]** let's just Define use client at the top  
**[3:40:25]** and let's just fix the error so country  
**[3:40:27]** select and let's just return a div like  
**[3:40:30]** this and let's go back into models runs  
**[3:40:33]** model and import country select right  
**[3:40:36]** here at the top dot dot slash input  
**[3:40:38]** slash country select great  
**[3:40:41]** and now I'm going to open uh this again  
**[3:40:43]** and you can see we no longer have an  
**[3:40:45]** error we just have a well an empty space  
**[3:40:47]** because this is just an empty div so go  
**[3:40:48]** back into inputs country select and  
**[3:40:50]** we're going to start working uh on this  
**[3:40:52]** now so first thing we need is to create  
**[3:40:56]** a hook called use countries uh that will  
**[3:40:59]** load all of our countries so let's go  
**[3:41:01]** ahead and let's close this components  
**[3:41:03]** folder and let's go into Hooks and  
**[3:41:05]** create a new file use  
**[3:41:08]** countries.ps all right and that use  
**[3:41:11]** countries hook will use a package called  
**[3:41:13]** world countries so let's go into our  
**[3:41:15]** terminal I'm going to shut down the  
**[3:41:17]** application and let's write npm install  
**[3:41:20]** world dash countries  
**[3:41:25]** great now I'm gonna import countries  
**[3:41:28]** from world dash countries  
**[3:41:33]** and that is it we have the types all  
**[3:41:35]** right so you don't have to start the  
**[3:41:38]** application yet because we're gonna have  
**[3:41:39]** to install another package but let's  
**[3:41:41]** just finish writing this hook so first  
**[3:41:43]** let's define formatted countries which  
**[3:41:46]** we're going to use in our select input  
**[3:41:48]** which you will see in a moment so cons  
**[3:41:51]** formatted countries like this is equal  
**[3:41:55]** to countries which we have from this  
**[3:41:57]** world countries.map  
**[3:42:00]** country  
**[3:42:02]** and let's just see so countries I made a  
**[3:42:05]** mistakes here so countries like that  
**[3:42:06]** make sure these countries Maps the  
**[3:42:08]** import from here so countries.map and  
**[3:42:12]** we're going to return an object so make  
**[3:42:14]** sure you open parentheses like this and  
**[3:42:16]** inside write an object  
**[3:42:19]** and we're going to remap some of the  
**[3:42:21]** values so value is going to be country  
**[3:42:24]** Dot cca2  
**[3:42:27]** label is going to be country dot name  
**[3:42:30]** dot comment  
**[3:42:32]** plaque is going to be a country dot flag  
**[3:42:36]** uh lat length is going to be  
**[3:42:39]** country.let and LNG which is sort for  
**[3:42:42]** latitude and longitude  
**[3:42:44]** and region is going to be a country that  
**[3:42:46]** region great and you will actually get  
**[3:42:50]** autocomplete for this certificate type  
**[3:42:52]** region you should get a region like this  
**[3:42:54]** same for cca2 so if you type country dot  
**[3:42:56]** you should get cca2 Auto completed here  
**[3:42:59]** because we have the types in countries  
**[3:43:01]** right here great so we now have  
**[3:43:03]** formatted countries and let's create  
**[3:43:04]** this hook now so conscious countries  
**[3:43:09]** and first let's define the function  
**[3:43:11]** called get all so const get all all it's  
**[3:43:14]** going to do is just return formatted  
**[3:43:16]** countries like that and then we're gonna  
**[3:43:18]** get another function get by value so  
**[3:43:20]** const get by value is going to accept a  
**[3:43:23]** value which is a type of string  
**[3:43:25]** and we're going to return permitted  
**[3:43:28]** countries that find item  
**[3:43:31]** item that value is equal to Value like  
**[3:43:35]** that  
**[3:43:36]** so what we're going to do uh here  
**[3:43:41]** my bad  
**[3:43:43]** like this  
**[3:43:44]** so basically what we will do in a getby  
**[3:43:47]** value is we're going to search the  
**[3:43:48]** formatted countries map and we're going  
**[3:43:50]** to find an item which value matches the  
**[3:43:54]** value which we will pass in this  
**[3:43:55]** function when we use it in the future  
**[3:43:57]** great and let's just return an object  
**[3:44:01]** which exposes that all and get by value  
**[3:44:04]** like this and Export default use entries  
**[3:44:08]** great so that should be our hook and now  
**[3:44:12]** let's go back into uh inputs so  
**[3:44:14]** components inputs country select right  
**[3:44:17]** here and let's finish writing this hook  
**[3:44:19]** so for that we're going to need another  
**[3:44:21]** import select from react Dash select and  
**[3:44:26]** we need to install this package so let's  
**[3:44:28]** go back into our terminal and run npm  
**[3:44:30]** install react Dash select  
**[3:44:37]** great  
**[3:44:40]** it has the types and now we can go ahead  
**[3:44:42]** and run npm run Dev and just refresh  
**[3:44:46]** your localhost so you're seeing the most  
**[3:44:48]** up-to-date stuff great  
**[3:44:51]** now let's uh the export and Define a  
**[3:44:54]** type for the value which this input will  
**[3:44:56]** accept so export type country select  
**[3:45:00]** value  
**[3:45:01]** is equal to flag which is a string  
**[3:45:05]** like this flag which is a string  
**[3:45:07]** playable which is a string as well let L  
**[3:45:11]** and G which is an array of numbers  
**[3:45:14]** region which is a string and value which  
**[3:45:18]** is a string  
**[3:45:20]** as well great and now let's create an  
**[3:45:23]** interface so I'm just gonna open my  
**[3:45:25]** model again  
**[3:45:26]** just to have it here no you don't have  
**[3:45:28]** to but uh it will be good for you to see  
**[3:45:31]** the changes you're doing now let's  
**[3:45:33]** create an interface for this country  
**[3:45:34]** select here so interface entry select  
**[3:45:38]** country select props is going to accept  
**[3:45:41]** a value which is optional and the value  
**[3:45:43]** is going to be well this value right  
**[3:45:45]** here country select value like that and  
**[3:45:49]** on change function is going to have that  
**[3:45:52]** value  
**[3:45:53]** as well can't we select value and it's  
**[3:45:56]** going to return a void like that and now  
**[3:45:58]** we can assign that so react FC  
**[3:46:01]** country select props  
**[3:46:03]** and let's just extract these values so  
**[3:46:06]** value and on change like that great  
**[3:46:10]** and now inside first let's use our newly  
**[3:46:13]** created hooks so cons we're going to  
**[3:46:16]** extract get all from use countries like  
**[3:46:19]** this and you can import use countries  
**[3:46:22]** from ad slash app slash hooks use  
**[3:46:25]** countries like that if ad isn't working  
**[3:46:27]** for you you can go ahead and use  
**[3:46:31]** uh dot dot slash abbreviation like that  
**[3:46:34]** but I'm going to stay with a hook like  
**[3:46:36]** this great so now we can fetch all  
**[3:46:38]** countries here great and now inside this  
**[3:46:41]** div inside let's actually use our react  
**[3:46:43]** select here so I'm gonna go ahead and  
**[3:46:45]** write select like this it's a  
**[3:46:48]** self-closing tag and I'm gonna give it a  
**[3:46:51]** placeholder of anywhere  
**[3:46:54]** I'm gonna make sure it's clearable so  
**[3:46:57]** it's clearable you can see we already  
**[3:46:59]** have our little select here but  
**[3:47:00]** currently it has no options we're gonna  
**[3:47:02]** fix that in a moment options are going  
**[3:47:05]** to be well this get all function here so  
**[3:47:08]** just go ahead and assign this get all  
**[3:47:09]** function and execute it like that  
**[3:47:12]** and now if you try you can actually see  
**[3:47:14]** that we have all of our countries here  
**[3:47:16]** so I can search for Croatia I can search  
**[3:47:18]** for United Kingdom United States I can  
**[3:47:21]** search for Greece great uh and now let's  
**[3:47:24]** continue modifying our select here so  
**[3:47:26]** the current value is going to be value  
**[3:47:28]** whatever value is passed in our props  
**[3:47:31]** right here on change  
**[3:47:35]** is going to have a value right here and  
**[3:47:38]** it's going to be an arrow function  
**[3:47:41]** which is going to uh call the prop on  
**[3:47:44]** change right here  
**[3:47:46]** and pass this value as country select  
**[3:47:50]** value  
**[3:47:52]** like that great  
**[3:47:54]** now below that  
**[3:47:56]** um we're gonna write a custom label a  
**[3:47:59]** custom option label for our select so go  
**[3:48:01]** ahead and write format option label like  
**[3:48:04]** that  
**[3:48:05]** it's going to accept an option which is  
**[3:48:07]** a type of any  
**[3:48:09]** and it's going to return uh some jsx so  
**[3:48:12]** let's go ahead and let's write a div  
**[3:48:15]** inside like this  
**[3:48:20]** all right and it's going to have a class  
**[3:48:22]** name of Plex Black slash row items that  
**[3:48:26]** are Center and gap-3  
**[3:48:28]** and inside of that create another div  
**[3:48:32]** we're just going to use this option  
**[3:48:34]** right here option dot flag  
**[3:48:38]** all right and uh below that we're going  
**[3:48:41]** to create another div we're just going  
**[3:48:43]** to write option dot label and we're  
**[3:48:46]** going to add a comma here and a space  
**[3:48:49]** and open another div below that  
**[3:48:53]** uh my bad so option.label comma space  
**[3:48:56]** and below that write a span which is  
**[3:49:00]** going to hold option that region like  
**[3:49:02]** that and give span a class name of that  
**[3:49:06]** slash neutral Dash 800 and ml1 like that  
**[3:49:11]** and now if you try you can see that we  
**[3:49:13]** have a much better looking  
**[3:49:15]** um  
**[3:49:16]** much better looking uh search not with  
**[3:49:18]** the looking options if I search for  
**[3:49:19]** Croatia you can see I have the little  
**[3:49:21]** flag but what I want to do is I want to  
**[3:49:23]** show that one of these labels is a bit  
**[3:49:25]** darker than the other so I'm going to  
**[3:49:27]** change this text neutral 800 to maybe  
**[3:49:30]** 500 like that  
**[3:49:32]** and yeah that looks much better so now  
**[3:49:34]** the main focus is the country but we can  
**[3:49:36]** also see the region like America's  
**[3:49:38]** Europe Asia great great great great job  
**[3:49:41]** all right and now that we have finished  
**[3:49:43]** our format option label let's write some  
**[3:49:46]** class names here so it matches the  
**[3:49:48]** inputs which we have created in our  
**[3:49:50]** login and register functions so go ahead  
**[3:49:54]** and write class names here  
**[3:49:56]** sorry class names here  
**[3:49:59]** and let's write control  
**[3:50:02]** and just expose p-3 border Dash two all  
**[3:50:08]** right and you can see how it enlarged  
**[3:50:10]** our entire control great input  
**[3:50:14]** is going to have a class name of  
**[3:50:15]** backslash LG  
**[3:50:18]** and let's just make sure you write a  
**[3:50:20]** comma here a comma here an option  
**[3:50:22]** is going to have text LG as well great  
**[3:50:27]** and now you see my our text is much much  
**[3:50:29]** better and much larger looking great and  
**[3:50:33]** now you can see we have this blue uh  
**[3:50:35]** color here so let's just change that as  
**[3:50:37]** well by uh using the prop called theme  
**[3:50:40]** so we're gonna accept theme like that  
**[3:50:43]** uh and we're gonna return a function  
**[3:50:46]** which returns an immediate object and  
**[3:50:48]** we're going to spread the current theme  
**[3:50:50]** inside like this and then we're going to  
**[3:50:54]** write border radius to be six  
**[3:50:57]** and colors inside of that object we're  
**[3:51:00]** going to spread theme dot colors so we  
**[3:51:02]** preserve all the other colors but we're  
**[3:51:04]** just going to change the primary color  
**[3:51:05]** to be black  
**[3:51:08]** and the primary 25 is going to be  
**[3:51:11]** hashtag ffe4e6  
**[3:51:17]** great so now our input matches the other  
**[3:51:20]** inputs which we have on the website and  
**[3:51:22]** you can see how it uses this reddish  
**[3:51:24]** color that matches our Airbnb color  
**[3:51:26]** great great job so of course we had an  
**[3:51:28]** error because currently we cannot submit  
**[3:51:30]** anything yet great and that is actually  
**[3:51:33]** it for our country select great great  
**[3:51:35]** job and now let's go back into our rent  
**[3:51:39]** model so go ahead and go into  
**[3:51:42]** components models rent model right here  
**[3:51:44]** and Country select should probably be  
**[3:51:47]** red right now because of course we don't  
**[3:51:49]** have anything to change here so let's go  
**[3:51:52]** ahead and rightly on change function  
**[3:51:53]** here I'm just going to accept a value  
**[3:51:56]** and we're going to run set custom value  
**[3:51:59]** and the ID is going to be location and  
**[3:52:02]** we're going to pass the value like that  
**[3:52:04]** so the same thing we did here when we  
**[3:52:06]** passed the category set custom value we  
**[3:52:08]** pass the ID of category and the value  
**[3:52:10]** category so right here we're using the  
**[3:52:13]** ID of location and passing the value as  
**[3:52:15]** well great uh and now right here where  
**[3:52:18]** we used a category let's copy and paste  
**[3:52:21]** that and write location and watch  
**[3:52:24]** location like that and now we can use  
**[3:52:26]** this location constant to assign it as a  
**[3:52:30]** value to our country select like this so  
**[3:52:32]** value is going to be equal to location  
**[3:52:34]** great  
**[3:52:36]** and now if you save then try to select  
**[3:52:39]** Croatia you can see that Croatia is  
**[3:52:40]** selected I can go back and I can select  
**[3:52:42]** something here go forward and Croatia  
**[3:52:44]** stays selected I can go back and skiing  
**[3:52:46]** says stays connected here as well great  
**[3:52:49]** great job but one thing we are missing  
**[3:52:51]** here is the map so that's what we're  
**[3:52:53]** gonna add now and you can also as you  
**[3:52:55]** can see you can clear Croatia if you  
**[3:52:57]** want to I think this is really really  
**[3:52:58]** cool great now below that we need to add  
**[3:53:01]** our Mac so let's go ahead and write map  
**[3:53:04]** like this  
**[3:53:06]** let's save and of course we're going to  
**[3:53:09]** get an error because Mac does not exist  
**[3:53:10]** so let's go ahead into our components  
**[3:53:15]** and just in the general root component  
**[3:53:17]** so no need to create an input or models  
**[3:53:19]** of number just in components create a  
**[3:53:21]** new component called map that's the SX  
**[3:53:24]** inside great and let's mark it as use  
**[3:53:27]** client  
**[3:53:29]** and let's name it map  
**[3:53:33]** now let's just return a empty div and  
**[3:53:36]** Export default map  
**[3:53:39]** like that then go back into rent model  
**[3:53:42]** and just import map the same way you did  
**[3:53:45]** with country select so you can import  
**[3:53:46]** map from dot dot slash map great  
**[3:53:49]** and now if you open the rent model again  
**[3:53:52]** well nothing should appear here but you  
**[3:53:54]** should not have an error great  
**[3:53:56]** and now we have to install a couple of  
**[3:53:59]** packages here so let's go ahead in our  
**[3:54:01]** terminal I'm going to shut down the  
**[3:54:03]** application  
**[3:54:05]** and let's first write npm install  
**[3:54:06]** leaflet  
**[3:54:09]** and then let's install the types for the  
**[3:54:11]** leaflet so npm install Dash capital D at  
**[3:54:14]** type slash leaflet  
**[3:54:19]** great and then let's install react lip  
**[3:54:22]** LED so npm install react Dash leaflet  
**[3:54:27]** at that  
**[3:54:29]** great and now we can go ahead and run  
**[3:54:32]** the application again  
**[3:54:33]** and just refresh your localhost if you  
**[3:54:35]** shut down the application grid now I'm  
**[3:54:37]** going to add some imports so import L  
**[3:54:39]** from leaflet like that I'm going to  
**[3:54:42]** import map container from reactly flat  
**[3:54:47]** and I'm also going to put marker and  
**[3:54:49]** tile  
**[3:54:50]** layer like that great  
**[3:54:53]** and now I'm gonna import some CSS here  
**[3:54:57]** so import leaflet slash list slash  
**[3:55:01]** leaflet dot CSS like that  
**[3:55:05]** import marker icon 2x from B flat Dash  
**[3:55:11]** list  
**[3:55:12]** Dash Images dash marker icon 2x PNG like  
**[3:55:18]** that  
**[3:55:19]** import marker icon from leaflet slash  
**[3:55:23]** this slash Images slash marker Dash  
**[3:55:27]** icon.png and import marker Shadow from  
**[3:55:31]** leaflet slash list slash Images slash  
**[3:55:33]** marker  
**[3:55:34]** shadow.png like that so we need this  
**[3:55:37]** three to make to make to ensure our  
**[3:55:40]** marker works because this leaflet  
**[3:55:41]** package is not exactly supported in  
**[3:55:43]** react it's an open source project so we  
**[3:55:46]** need to do a little bit more work to  
**[3:55:47]** make it function but don't worry it's  
**[3:55:49]** not that complicated uh and now we're  
**[3:55:52]** gonna write a function here delete  
**[3:55:55]** L that icon Capital icon so make sure  
**[3:55:58]** the icon is capital like this that  
**[3:56:01]** default also Capital that prototype dot  
**[3:56:06]** underscore that icon URL like that and  
**[3:56:10]** we're going to get an error here that  
**[3:56:11]** the get icon URL does not exist so that  
**[3:56:15]** actually exists but it's a typescript  
**[3:56:16]** error so just write uh add PS ignore  
**[3:56:19]** comment right here so we don't get that  
**[3:56:22]** error because it's actually correct but  
**[3:56:24]** well it's an open source project and  
**[3:56:26]** it's not fully maintained and now let's  
**[3:56:28]** write L that icon that default that  
**[3:56:31]** merge options  
**[3:56:34]** and open an object here and just write  
**[3:56:36]** icon URL  
**[3:56:38]** marker item that Source below that icon  
**[3:56:42]** retina URL marker icon 2x that source  
**[3:56:47]** and below that shadow URL marker shadow  
**[3:56:51]** that source so basically we import this  
**[3:56:55]** pngs right here from the package leaflet  
**[3:56:57]** and then we assign it to the icon right  
**[3:57:01]** here so we use this marker icon 2x we  
**[3:57:03]** use this micro icon and marker shadow of  
**[3:57:05]** source to re-set these options because  
**[3:57:08]** by default unfortunately They Don't  
**[3:57:09]** Really Work correctly great  
**[3:57:12]** and now I'm just going to create an  
**[3:57:14]** interface for this map so interface map  
**[3:57:16]** props is going to have a center option  
**[3:57:19]** which is optional and it's gonna accept  
**[3:57:22]** an array of numbers which are also going  
**[3:57:23]** to be known as latitude and longitude  
**[3:57:26]** great and now I'm gonna open this and go  
**[3:57:30]** to step two right here so you can  
**[3:57:32]** actually see what we're writing so  
**[3:57:33]** instead of this div we're going to use  
**[3:57:35]** map container which we have imported  
**[3:57:39]** right here from reactly Flat uh all  
**[3:57:42]** right and let's actually save this to  
**[3:57:44]** see if we can see anything right now  
**[3:57:46]** okay it looks like we yeah okay we can  
**[3:57:49]** see something but not uh nothing too  
**[3:57:52]** much all right uh now let's give it a  
**[3:57:54]** center  
**[3:57:55]** which is going to be uh this property  
**[3:57:58]** here so let's assign this props while  
**[3:58:00]** we're already here react FC map props  
**[3:58:03]** and let's extract Center  
**[3:58:05]** and let's give it a prop of Center as L  
**[3:58:08]** that let LNG  
**[3:58:11]** uh expression like that pipe pipe we're  
**[3:58:15]** going to give it a default value of 51  
**[3:58:17]** comma minus 0.09 you can modify this but  
**[3:58:23]** I'm just giving it a placeholder if it  
**[3:58:25]** happens that we have not passed anything  
**[3:58:26]** in the center so if we have not selected  
**[3:58:28]** any country by default we're just gonna  
**[3:58:30]** point to the center of the map using  
**[3:58:32]** this coordinates you can modify this  
**[3:58:34]** coordinates however you want it's not  
**[3:58:35]** required for them to be exactly this all  
**[3:58:38]** right  
**[3:58:39]** uh and now I'm going to add a zoom which  
**[3:58:42]** is also going to depend on the center so  
**[3:58:43]** if we have some uh some latitude and  
**[3:58:46]** long we're going to zoom in a bit more  
**[3:58:47]** otherwise we're going to zoom out like  
**[3:58:49]** that all right  
**[3:58:51]** I'm going to select another option here  
**[3:58:52]** uh scroll will Zoom is going to be false  
**[3:58:55]** and we're going to give it a class name  
**[3:58:57]** of H dash open Square work it's 35  
**[3:59:02]** wbh and rounded LG like that all right  
**[3:59:07]** uh great  
**[3:59:09]** and right now we don't see anything yet  
**[3:59:11]** and that is because we have to add some  
**[3:59:14]** Styles in our globals.css all right so  
**[3:59:17]** let's go into our app right here into  
**[3:59:21]** globals.css and let's add dot leaflet  
**[3:59:25]** dot bottom  
**[3:59:26]** dot lead flat uh control dot leaflet  
**[3:59:35]** sorry pane like this dot leaflet Dash  
**[3:59:40]** top  
**[3:59:41]** and we're going to reset the Z index so  
**[3:59:43]** Z Dash index is going to be 0 and make  
**[3:59:45]** sure you add important  
**[3:59:48]** unfortunately we have to do this through  
**[3:59:49]** CSS there is no other way to do it all  
**[3:59:52]** right and now we can go back into  
**[3:59:55]** components map right here and let's just  
**[3:59:59]** reset our application to make sure  
**[4:00:01]** everything is working so I'm going to  
**[4:00:02]** since we change the Styles I'm going to  
**[4:00:04]** shut down the application and I'm going  
**[4:00:06]** to run npn run Dev again and I'm going  
**[4:00:08]** to reset everything  
**[4:00:09]** and just make sure you refresh your  
**[4:00:11]** localhost great so let's check again if  
**[4:00:14]** anything has changed and yes so after I  
**[4:00:16]** refresh my application you can see that  
**[4:00:18]** I have  
**[4:00:19]** um this great little box right here so  
**[4:00:22]** just to  
**[4:00:24]** recollect everything we've done here so  
**[4:00:26]** make sure you added these leaflet CSS  
**[4:00:29]** here make sure you have the leaflet  
**[4:00:31]** package make sure you have the react  
**[4:00:33]** leaflet package and make sure you also  
**[4:00:35]** have the types for react leaflet make  
**[4:00:37]** sure you reassign all of these marker  
**[4:00:39]** icons using this merge options right  
**[4:00:42]** here  
**[4:00:43]** great and make sure you edit this class  
**[4:00:45]** name here and make sure in globals that  
**[4:00:48]** you have this is the index because since  
**[4:00:49]** you're working in a model uh it has some  
**[4:00:52]** problems so we have to override it like  
**[4:00:54]** that all right so why is our map Gray  
**[4:00:56]** well because it's missing a tile layer  
**[4:01:00]** um component which we imported right  
**[4:01:02]** here  
**[4:01:04]** so in order to write this entire layer  
**[4:01:07]** we're going to need to know the URL and  
**[4:01:09]** attribution right here so there are two  
**[4:01:11]** options you can do this you can either  
**[4:01:13]** follow exactly what I write here in the  
**[4:01:15]** code or you can search for reactly flat  
**[4:01:19]** right here in Google and you can just  
**[4:01:21]** copy this tile layer right here because  
**[4:01:24]** that's what you need basically we need  
**[4:01:26]** to write this attribution which is a  
**[4:01:28]** very long text and this URL which is  
**[4:01:30]** also a very long text you can just go  
**[4:01:32]** ahead and copy this style layer like  
**[4:01:34]** this but I'm going to write it out if  
**[4:01:36]** anyone wants to write it out here so  
**[4:01:37]** we're going to write  
**[4:01:39]** style layer here  
**[4:01:43]** and I'm going to give it a URL  
**[4:01:46]** of https  
**[4:01:48]** dash dash we're going to open curling  
**[4:01:50]** brackets s dot tile dot open street map  
**[4:01:55]** dot org slash open curly brackets again  
**[4:02:00]** Zed slash open color brackets again X  
**[4:02:03]** it's another slash and just write y at  
**[4:02:08]** the end dot PNG like that  
**[4:02:11]** and if you go back you can actually  
**[4:02:12]** already see our map working great uh if  
**[4:02:17]** it if it's not working for you you  
**[4:02:19]** probably made a mistake in this URL in  
**[4:02:21]** tile layer right here so again if you  
**[4:02:24]** can see what I'm writing here or for  
**[4:02:26]** some reason it's just not working for  
**[4:02:27]** you just Google react leaflet and click  
**[4:02:30]** on the first link right here and you can  
**[4:02:32]** just copy this entire tile layer if you  
**[4:02:34]** want to so I'm going to show you how  
**[4:02:35]** that looks I will just copy and paste  
**[4:02:37]** this  
**[4:02:38]** and you can see that uh just wait for  
**[4:02:41]** this refresh you can see it's exactly  
**[4:02:42]** the same but we just added this  
**[4:02:44]** openstreetmap contributors right here so  
**[4:02:46]** feel free to copy and paste that uh from  
**[4:02:49]** here and you actually don't need this  
**[4:02:52]** attribution as I've learned but just in  
**[4:02:54]** case it changes in the future maybe you  
**[4:02:56]** will need it all right  
**[4:02:58]** but if you try and remove this  
**[4:03:00]** attribution and the URL it's not going  
**[4:03:03]** to work your map is going to return back  
**[4:03:05]** uh to Gray  
**[4:03:07]** all right  
**[4:03:09]** and now we can close this actually uh  
**[4:03:12]** and what we have to do now is well we  
**[4:03:14]** have to pass it this Center prop so I'm  
**[4:03:17]** gonna close everything just so it's  
**[4:03:19]** simpler I'm gonna go into app components  
**[4:03:21]** model rent model right here and I'm  
**[4:03:24]** gonna go into location this here and in  
**[4:03:27]** this map  
**[4:03:28]** I'm just going to add a center which is  
**[4:03:30]** going to store location question mark  
**[4:03:33]** dot l l a t LNG like this so latitude  
**[4:03:37]** dot longitude great and now if I try and  
**[4:03:40]** select pressure for example uh oh yeah  
**[4:03:43]** it's not working the reason it's not  
**[4:03:45]** working is we have to uh we have to  
**[4:03:47]** import this map in a specific way I know  
**[4:03:50]** this all seems weird but yes the map  
**[4:03:52]** we're using is not exactly supported in  
**[4:03:54]** react so we have to do some tricks to  
**[4:03:56]** make it work with all the server-side  
**[4:03:57]** rendering and everything so instead of  
**[4:04:00]** importing map like this  
**[4:04:03]** I'm just going to copy this path right  
**[4:04:06]** here so we're not going to import it  
**[4:04:07]** here instead what we're going to do is  
**[4:04:10]** we are going to dynamically import it  
**[4:04:13]** and re-render it using this location  
**[4:04:15]** right here so what I'm going to write is  
**[4:04:17]** const map is equal to news memo  
**[4:04:20]** which you can import from a react right  
**[4:04:23]** here at the top  
**[4:04:25]** and it's going to return Dynamic which  
**[4:04:28]** you can import from next  
**[4:04:29]** slash Dynamic right here  
**[4:04:32]** all right and that Dynamic is gonna  
**[4:04:35]** write another arrow function inside  
**[4:04:37]** which is going to import  
**[4:04:39]** dot dot slash map like that and I'm just  
**[4:04:43]** gonna add a comma after this and open an  
**[4:04:46]** object and write SSR pulse like that and  
**[4:04:49]** don't remember to add the dependency  
**[4:04:52]** array right here for use memo and we are  
**[4:04:54]** going to re-render this Dynamic map  
**[4:04:56]** every time location changes so I'm just  
**[4:04:58]** going to paste the location right here  
**[4:05:00]** and yes we get a warning because it says  
**[4:05:02]** that it's unnecessary because nothing in  
**[4:05:04]** this username depends on location but we  
**[4:05:06]** know that our map does depend on the  
**[4:05:09]** location so yeah we can just ignore this  
**[4:05:10]** warning for now so  
**[4:05:12]** basically this map import is a use memo  
**[4:05:15]** uh which returns a dynamic import which  
**[4:05:19]** Returns the actual import and it has an  
**[4:05:21]** options that removes the SSR type of  
**[4:05:24]** loading this map great so I'm just going  
**[4:05:26]** to refresh this  
**[4:05:28]** I'm going to go into Airbnb your home  
**[4:05:29]** I'm going to select some pools and I'm  
**[4:05:31]** going to write Croatia  
**[4:05:34]** and you can see that it's zoomed in here  
**[4:05:37]** on Croatia but one thing we're missing  
**[4:05:38]** that I forgot is the map marker so let's  
**[4:05:41]** go back into map component into  
**[4:05:44]** components uh map right here and Below  
**[4:05:48]** tile layer we're going to add a  
**[4:05:50]** conditional so Center and end  
**[4:05:53]** open parenthesis right here and just  
**[4:05:56]** write marker like that and we're going  
**[4:05:58]** to give it some crops so position is  
**[4:06:01]** going to be Center as l dot l a t l m g  
**[4:06:06]** expression like that great and you can  
**[4:06:09]** see that now it points exactly in  
**[4:06:10]** Croatia or if I select United States it  
**[4:06:14]** points to United States if I point to  
**[4:06:16]** India it points to India I'm going to  
**[4:06:20]** Greece it points to Greece if I go back  
**[4:06:22]** and go forward you can see that it's all  
**[4:06:24]** saved amazing amazing job you just  
**[4:06:27]** finished uh the location part of our  
**[4:06:30]** rent model in the next part uh we're  
**[4:06:33]** gonna add some counters and some image  
**[4:06:36]** uploads and some other really cool stuff  
**[4:06:38]** great job  
**[4:06:40]** so we're going to continue by creating  
**[4:06:43]** the next step in the rent model or  
**[4:06:45]** listing creation model and that step is  
**[4:06:48]** info so we're going to find our if  
**[4:06:51]** clause for steps dot location right here  
**[4:06:53]** and we're going to create another one  
**[4:06:55]** just below that if step is equal to  
**[4:06:58]** steps dot info like that and in that  
**[4:07:02]** case we're going to change the body  
**[4:07:03]** content  
**[4:07:05]** the following I'm going to create a div  
**[4:07:07]** right here put a class name  
**[4:07:09]** Flex Flex Dash call gap-8  
**[4:07:13]** and inside of that we're going to add a  
**[4:07:15]** heading again  
**[4:07:18]** which we already have imported  
**[4:07:20]** we're going to give it a title of share  
**[4:07:23]** some basics  
**[4:07:26]** about your place  
**[4:07:28]** and the subtitle is going to be what  
**[4:07:31]** amenities  
**[4:07:33]** do you have like that and now if you  
**[4:07:37]** click next right here you can see we  
**[4:07:40]** load our info step if you go back we  
**[4:07:42]** load our map and back once again we have  
**[4:07:44]** the category but if you go three times  
**[4:07:46]** uh we load our info so share some Basics  
**[4:07:49]** about your place and a question what  
**[4:07:51]** amenities do you have great so in order  
**[4:07:54]** to do this we're gonna have to create  
**[4:07:56]** another component here and that  
**[4:07:57]** component is going to be called a  
**[4:07:59]** counter so we're going to write counter  
**[4:08:01]** like this  
**[4:08:02]** make sure you don't misspell it like I  
**[4:08:04]** do so counter  
**[4:08:06]** like that and you can just save and of  
**[4:08:09]** course we get the error because it does  
**[4:08:11]** not exist so let's go into components  
**[4:08:13]** inputs and create a new file called  
**[4:08:16]** counter.psx like that make sure you mark  
**[4:08:19]** it as use client at top and just write  
**[4:08:22]** uh let's just Define this so counter  
**[4:08:25]** empty div and now let's go back into  
**[4:08:28]** models rent model right here and let's  
**[4:08:31]** just import this counter  
**[4:08:34]** from counter so you can import counter  
**[4:08:37]** from dot dot slash input slash counter  
**[4:08:39]** right here  
**[4:08:42]** like that great and now I'm gonna keep  
**[4:08:45]** my  
**[4:08:46]** um rent model open at the third step  
**[4:08:49]** right here so I can see what I'm doing  
**[4:08:52]** great let's go back into counter and  
**[4:08:54]** let's create an interface for it so  
**[4:08:55]** interface counter  
**[4:08:58]** props it's gonna have a title which is a  
**[4:09:01]** type of string it's going to have a  
**[4:09:03]** subtitle  
**[4:09:04]** which is also a type of string a value  
**[4:09:06]** which is a type of number and on change  
**[4:09:09]** which sends the value which is a type of  
**[4:09:12]** number and just returns an empty void  
**[4:09:15]** grade now let's assign this props right  
**[4:09:17]** here so react FC is equal to counter  
**[4:09:20]** props  
**[4:09:21]** and let's extract that so title subtitle  
**[4:09:24]** value and on change like that great  
**[4:09:29]** now I'm going to define a couple of  
**[4:09:31]** functions here so I'm going to write  
**[4:09:32]** const on ADD  
**[4:09:34]** with capital A so constant add is going  
**[4:09:37]** to be used callback  
**[4:09:39]** and you can import use callback from  
**[4:09:41]** react right here at the top don't forget  
**[4:09:43]** to give it the dependency array like  
**[4:09:45]** this and inside of that uh we're gonna  
**[4:09:48]** basically change our values so we're  
**[4:09:50]** going to write on change and we're going  
**[4:09:52]** to pass the value which is the current  
**[4:09:54]** value plus one so we're going to  
**[4:09:56]** increase it and we're going to use  
**[4:09:58]** dependencies on change and value here  
**[4:10:00]** great now let's write the function on  
**[4:10:03]** reduce so const on reduce is equal to  
**[4:10:05]** use callback  
**[4:10:07]** and don't forget uh we have to add the  
**[4:10:10]** dependency array as well here  
**[4:10:12]** and first let's check if the value is  
**[4:10:14]** its minimal required amount which is  
**[4:10:16]** number one so we don't want our counters  
**[4:10:18]** to be able to go to minus or negative  
**[4:10:20]** numbers so if value is equal to one  
**[4:10:24]** we're just gonna return and break the  
**[4:10:26]** function and otherwise we're gonna send  
**[4:10:28]** on change and the value we're going to  
**[4:10:29]** send is value minus one like that so for  
**[4:10:32]** that we have to use value and on change  
**[4:10:34]** like that great and now we can start  
**[4:10:38]** styling uh our counter right here so go  
**[4:10:41]** into this divs right here and let's give  
**[4:10:43]** this a class name  
**[4:10:45]** of flex Flex slash row items Dash Center  
**[4:10:49]** justify Dash between like that great and  
**[4:10:53]** inside of that create another div with  
**[4:10:55]** the class name of flex Flex Dash hole  
**[4:10:59]** like that  
**[4:11:00]** and inside of that create a div with a  
**[4:11:03]** class name of pump Dash medium and give  
**[4:11:07]** it a value inside of title like that  
**[4:11:10]** and now let's go back into rent model  
**[4:11:14]** and let's give this counter a title  
**[4:11:16]** right so for now I'm just gonna write  
**[4:11:18]** um number of guests for example  
**[4:11:22]** and you can see how it rendered uh here  
**[4:11:24]** back great now let's go back into  
**[4:11:26]** components inputs counter and let's  
**[4:11:29]** continue working on this so uh just  
**[4:11:31]** below this div which holds our title  
**[4:11:34]** let's add a div which is going to hold  
**[4:11:35]** our subtitle so let's give it the class  
**[4:11:37]** name of font light and text Gray Dash  
**[4:11:42]** 600.  
**[4:11:43]** and inside of that we're gonna pass our  
**[4:11:45]** subtitle and if you want to you can go  
**[4:11:48]** back into rent model and just give this  
**[4:11:50]** a subtitle of how many guests like that  
**[4:11:54]** and you can see how that is rendered  
**[4:11:56]** here as well we're going to change this  
**[4:11:57]** we're going to use some different title  
**[4:11:58]** and subtitle but just so you can see the  
**[4:12:00]** placeholder now all right  
**[4:12:03]** and now outside of these two divs uh  
**[4:12:06]** create another div right here and with  
**[4:12:07]** the class name of flex Flex Dash row  
**[4:12:10]** items Center and gap-4  
**[4:12:14]** all right and inside of that we're going  
**[4:12:16]** to create another div  
**[4:12:21]** like this uh we're just going to have an  
**[4:12:23]** on click on on reduce so this is going  
**[4:12:27]** to be our minus button and let's give it  
**[4:12:30]** a class name  
**[4:12:31]** so class name here is going to be w-10  
**[4:12:35]** h-10 rounded Dash full border Dash  
**[4:12:39]** square brackets 1 pixel border Dash  
**[4:12:42]** neutral Dash 400 Flex items Dash Center  
**[4:12:46]** justify Dash Center  
**[4:12:49]** text Dash neutral  
**[4:12:52]** Dash  
**[4:12:53]** 600  
**[4:12:55]** cursor Dash pointer  
**[4:12:58]** cover opacity minus 80 and transition  
**[4:13:02]** like that and you can see how we now  
**[4:13:06]** have a nice little button here and the  
**[4:13:08]** icon we're going to use is AI outline  
**[4:13:10]** minus so we're going to write a i  
**[4:13:12]** outline minus  
**[4:13:15]** between import from react Dash icons AI  
**[4:13:18]** right here at the top so react Dash  
**[4:13:20]** icons slash AI like that uh and you can  
**[4:13:23]** save this  
**[4:13:25]** and see how we have a little minus icon  
**[4:13:27]** right here great now just below this div  
**[4:13:31]** we're actually going to create a space  
**[4:13:33]** for the current value so for that we're  
**[4:13:35]** going to write last name  
**[4:13:36]** font light  
**[4:13:39]** text Excel and tax Dash neutral  
**[4:13:42]** Dash 600 like that and inside of that  
**[4:13:46]** we're going to pass value  
**[4:13:48]** great  
**[4:13:49]** uh and now we're gonna have our plus  
**[4:13:52]** button here and for that you can  
**[4:13:54]** actually copy this div right here and  
**[4:13:56]** you can just paste it below that  
**[4:13:59]** and now you can see we have the two  
**[4:14:01]** options right here and instead of AI  
**[4:14:03]** outline minus we're going to write AI  
**[4:14:04]** outline Plus  
**[4:14:06]** which you can import from react Dash  
**[4:14:09]** icons AI so we have ai outline minus n a  
**[4:14:11]** outline plus right here so these class  
**[4:14:13]** names are exactly the same as they are  
**[4:14:16]** for this one and except on reduce we're  
**[4:14:19]** going to add on ADD like that great now  
**[4:14:22]** let's go back into our rent model here  
**[4:14:25]** and let's change uh this to just guests  
**[4:14:29]** like that and this is going to be how  
**[4:14:31]** many guests do you allow and it's going  
**[4:14:34]** to be a question like that so it looks a  
**[4:14:35]** little bit uh better like that great and  
**[4:14:38]** now I'm going to give it a value of  
**[4:14:41]** guest account which right now does not  
**[4:14:44]** exist so let's go right here where we  
**[4:14:46]** Define category and location and write  
**[4:14:48]** const gas count watch guest count like  
**[4:14:53]** that and you can see that we have guess  
**[4:14:54]** count and the default is one and you can  
**[4:14:56]** go ahead and save and you can see how it  
**[4:14:58]** translated right here great now let's go  
**[4:15:02]** uh here to the counter and let's add the  
**[4:15:04]** on change  
**[4:15:06]** let's extract the value and let's write  
**[4:15:08]** set custom value  
**[4:15:12]** and let's give it an ID of guest account  
**[4:15:15]** and just pass the value here and I can  
**[4:15:17]** click save and now if you try and click  
**[4:15:20]** plus you can see how it increases if you  
**[4:15:22]** click minus you cannot go below one  
**[4:15:24]** great amazing job and now we're gonna  
**[4:15:27]** copy this counter a couple of times like  
**[4:15:30]** this and between them we're gonna add an  
**[4:15:33]** HR line like this and another one here  
**[4:15:36]** so it looks a little bit uh better great  
**[4:15:38]** for the second one we're gonna add the  
**[4:15:41]** title rooms and we're gonna write how  
**[4:15:44]** many  
**[4:15:44]** uh rooms do you have  
**[4:15:48]** [Music]  
**[4:15:51]** and for the last one we're gonna write  
**[4:15:52]** bathrooms  
**[4:15:55]** like this and we're gonna ask uh how  
**[4:15:58]** many bathrooms do you  
**[4:16:00]** have like that  
**[4:16:02]** great and now that we have guest rooms  
**[4:16:04]** and bathrooms we have to change all of  
**[4:16:07]** these custom values and values right  
**[4:16:08]** here so let's go here to the top and  
**[4:16:11]** let's create uh let's copy this two  
**[4:16:13]** times and for this one we're gonna write  
**[4:16:15]** room count  
**[4:16:18]** like this and this room count exists uh  
**[4:16:21]** right here we defined it and last one  
**[4:16:22]** we're gonna write bathroom count  
**[4:16:25]** like this so now we have guest count  
**[4:16:26]** room count and bathroom count great and  
**[4:16:29]** let's go here to the bottom and let's  
**[4:16:30]** replace these rooms so we're not going  
**[4:16:33]** to use gas count for the rooms we're  
**[4:16:34]** going to use room count and instead of  
**[4:16:36]** set custom value guest count we're going  
**[4:16:38]** to write Rune count  
**[4:16:40]** books  
**[4:16:42]** like that and for the bathrooms we're  
**[4:16:44]** going to change this to the bathroom  
**[4:16:45]** down and we're going to change the value  
**[4:16:47]** to bathrooms sorry bathroom  
**[4:16:51]** account like that  
**[4:16:53]** great and now you can try and you can  
**[4:16:56]** see how individually you can control  
**[4:16:58]** every one of them great amazing job  
**[4:17:01]** you'll finish the counters uh what we  
**[4:17:03]** will do next is uh the images using  
**[4:17:06]** cloudinary I'm very excited to do that  
**[4:17:08]** with you great job  
**[4:17:11]** let's continue and let's create our step  
**[4:17:14]** for uploading the image so that will be  
**[4:17:16]** the next step after these counters so  
**[4:17:19]** let's go and let's find our if clause  
**[4:17:22]** for info and just below that let's write  
**[4:17:25]** if  
**[4:17:27]** step is equal to steps dot images like  
**[4:17:30]** that and then let's change the body  
**[4:17:33]** content once again  
**[4:17:35]** let's write a div inside and let's give  
**[4:17:37]** it a class name of Plex Flex Dash call  
**[4:17:41]** gap-8 again and let's give it a heading  
**[4:17:47]** with a title of add a photo of your  
**[4:17:51]** place and a subtitle of show yes what  
**[4:17:56]** your place looks like exclamation point  
**[4:17:59]** great  
**[4:18:01]** and now if you click next you can see  
**[4:18:03]** that we have the image step right here  
**[4:18:05]** and we're going to create a component  
**[4:18:07]** for image uploads great now let's write  
**[4:18:10]** image upload like this at the bottom and  
**[4:18:14]** let's save and of course we're gonna get  
**[4:18:16]** an error so let's go into components  
**[4:18:19]** inputs right here and create a new file  
**[4:18:22]** image  
**[4:18:24]** upload.tsx right here and let's mark  
**[4:18:27]** this as us client  
**[4:18:29]** and let's just write image upload  
**[4:18:32]** and fix the error now we can go back  
**[4:18:35]** into rent model right here and import  
**[4:18:38]** this from dot dot slash input slash  
**[4:18:41]** image upload  
**[4:18:43]** great uh and now that the error is gone  
**[4:18:46]** let me just find where we are okay I'm  
**[4:18:49]** gonna keep my tab opened so step four  
**[4:18:52]** that is great  
**[4:18:54]** uh and let's go into image upload and in  
**[4:18:58]** order to start working on this first  
**[4:18:59]** we're going to need to create uh our  
**[4:19:02]** cloudinery account so go into Google and  
**[4:19:05]** type in cloudinary and select a first  
**[4:19:09]** link and we're going to click sign up  
**[4:19:12]** for free  
**[4:19:14]** great I'm going to use a sign up with  
**[4:19:16]** Google  
**[4:19:17]** agreed once you're in  
**[4:19:19]** um you can just finish this short survey  
**[4:19:21]** that they have for you great and once  
**[4:19:24]** you're in you can click on the dashboard  
**[4:19:26]** right here and you can see your Cloud  
**[4:19:29]** name right here amazing so that's it you  
**[4:19:33]** have a free cloudinary account no credit  
**[4:19:36]** card needed and you can see how much  
**[4:19:38]** you've used of it right here great now  
**[4:19:41]** to continue we're going to use the next  
**[4:19:44]** cloudinary package right here so I'm  
**[4:19:46]** going to zoom in a bit so you can see  
**[4:19:47]** what we have to install and what we have  
**[4:19:49]** to add so let's go ahead and let's shut  
**[4:19:51]** down the application and let's write npm  
**[4:19:54]** install next Dash cloudinary  
**[4:19:58]** great after this has been installed you  
**[4:20:01]** can actually go ahead and npm run Dev  
**[4:20:03]** your application again and as you can  
**[4:20:05]** see we have to add some environment  
**[4:20:07]** variables here so let's go and I'm gonna  
**[4:20:10]** close everything for now and I'm gonna  
**[4:20:11]** go into my DOT environment file right  
**[4:20:13]** here and the uh field that we need is  
**[4:20:17]** next underscore public underscore  
**[4:20:19]** cloudinary  
**[4:20:22]** underscore Cloud underscore name so let  
**[4:20:26]** me just confirm that I copied this  
**[4:20:28]** correctly  
**[4:20:29]** yes okay so the next underscore public  
**[4:20:31]** underscore cloudinary uh underscore  
**[4:20:34]** Cloud underscore name and the value  
**[4:20:36]** you're gonna paste in here uh is going  
**[4:20:39]** to be your Cloud name right here so go  
**[4:20:42]** ahead and copy that and just paste it  
**[4:20:44]** here like that all right  
**[4:20:47]** and now  
**[4:20:49]** you can go back into uh app components  
**[4:20:54]** inputs image upload right here and let's  
**[4:20:58]** actually start coding this so we're  
**[4:21:01]** going to import  
**[4:21:03]** clb upload widget from next Dash Cloud  
**[4:21:08]** generic we're also going to import image  
**[4:21:10]** from next slash image  
**[4:21:13]** and we're going to import  
**[4:21:15]** use  
**[4:21:16]** pullback from react  
**[4:21:19]** and we're going to import DB photo plus  
**[4:21:23]** from react Dash icons slash TV great now  
**[4:21:27]** let's uh declare some Global variables  
**[4:21:29]** for cloudinery so declare Global bar  
**[4:21:33]** cloudinary  
**[4:21:36]** like that great and now let's write the  
**[4:21:40]** interface for image upload props so  
**[4:21:42]** interface image  
**[4:21:44]** image upload props  
**[4:21:47]** is going to have on change  
**[4:21:50]** which has a value which is a type of  
**[4:21:52]** string and just returns a void and the  
**[4:21:55]** value is a type of string so these are  
**[4:21:57]** going to be URLs all right and now let's  
**[4:22:00]** assign these props here so react FC  
**[4:22:03]** image upload props  
**[4:22:07]** and let's extract on change and value  
**[4:22:10]** like that great and now let's write the  
**[4:22:14]** function for a successful upload so  
**[4:22:16]** const handle upload is going to be a  
**[4:22:19]** used callback which accepts a result  
**[4:22:21]** which is the type of any  
**[4:22:24]** and just open the arrow function here  
**[4:22:26]** don't forget the dependency array  
**[4:22:28]** and all we're going to do is call on  
**[4:22:30]** change from the props right here so call  
**[4:22:33]** on change and we're going to pass in  
**[4:22:35]** result dot info dot secure  
**[4:22:39]** underscore URL like this great and make  
**[4:22:44]** sure you pass the on change in the  
**[4:22:46]** dependency array like that all right and  
**[4:22:49]** now let's actually write this return  
**[4:22:50]** function here so what we're going to  
**[4:22:52]** write in here is CLD upload widget like  
**[4:22:56]** that it's a self-closing tag  
**[4:22:59]** and inside of that we're going to assign  
**[4:23:01]** on upload so on upload is going to call  
**[4:23:04]** this function handle upload which we  
**[4:23:06]** just defined upload press it can be  
**[4:23:09]** empty for now we're going to fill that  
**[4:23:10]** later and options  
**[4:23:14]** is going to be an object with Max files  
**[4:23:17]** one  
**[4:23:19]** all right and now it's actually not a  
**[4:23:22]** self-closing tab so go ahead and close  
**[4:23:25]** it like this CLD upload widget like that  
**[4:23:28]** and inside of that we're gonna open uh  
**[4:23:32]** curly brackets we're going to open a  
**[4:23:35]** function like this and we're gonna  
**[4:23:36]** distract her the structure open from it  
**[4:23:38]** like that and then you can return an  
**[4:23:41]** arrow function just like this great and  
**[4:23:44]** inside of that we're going to call  
**[4:23:45]** another return like this great and that  
**[4:23:50]** return is going to be a div  
**[4:23:54]** which on click  
**[4:23:57]** is going to call an arrow function which  
**[4:24:00]** is gonna called open question mark and  
**[4:24:02]** execute it  
**[4:24:04]** like this because there is a chance that  
**[4:24:07]** this open does not exist by the time you  
**[4:24:09]** open the model so just ensure that it  
**[4:24:11]** exists with this not make sure that this  
**[4:24:13]** exists but just ensure that you don't  
**[4:24:15]** get an error accidentally you could  
**[4:24:17]** technically just do this but it happened  
**[4:24:19]** to me that I got an error so just to  
**[4:24:21]** save yourself you can write this all  
**[4:24:23]** right and let's give it some class names  
**[4:24:25]** so class names are going to be the  
**[4:24:28]** following it's going to be a relative  
**[4:24:29]** cursor Dash  
**[4:24:32]** pointer  
**[4:24:34]** power opacity Dash 70 transition  
**[4:24:39]** border dashed border two  
**[4:24:45]** p 20.  
**[4:24:47]** border Dash neutral Dash 300 Flex Plex  
**[4:24:52]** Dash call justify Dash Center item slash  
**[4:24:57]** Center  
**[4:24:59]** gap-4 text Dash neutral Dash 600 like  
**[4:25:05]** that and inside of this div let's use  
**[4:25:07]** the TV photo Plus  
**[4:25:10]** like this  
**[4:25:12]** and I'm just going to refresh my local  
**[4:25:14]** post because I shut down the application  
**[4:25:17]** so I have to restart it like that  
**[4:25:21]** um all right let's just wait a moment  
**[4:25:22]** for this to be refreshed so we can see  
**[4:25:24]** the most up-to-date uh code  
**[4:25:27]** all right so I'm gonna open uh the  
**[4:25:30]** Airbnb or home again go to step two step  
**[4:25:32]** three and step four and you can see uh  
**[4:25:35]** that I have my little area here which I  
**[4:25:38]** can click and I'm just going to give a  
**[4:25:40]** size to this DB photo of Clips D like  
**[4:25:44]** this so it's a bit larger great that's  
**[4:25:46]** exactly what I wanted uh and just below  
**[4:25:48]** that I'm gonna give a div with a click  
**[4:25:51]** to upload a text and a class name of  
**[4:25:55]** font semi bold text LG like that  
**[4:25:59]** great  
**[4:26:01]** um and just below that we're gonna write  
**[4:26:03]** a conditional  
**[4:26:06]** which is going to call Value and end and  
**[4:26:09]** Open brackets like this and it's going  
**[4:26:12]** to return a div inside  
**[4:26:17]** and that Dave is going to have a last  
**[4:26:19]** name of absolute inset-0 W full and H  
**[4:26:25]** dash full like that and inside of that  
**[4:26:29]** div we're going to render an image  
**[4:26:33]** and we have already imported this image  
**[4:26:35]** from next slash image right here  
**[4:26:39]** let's give it an out of upload  
**[4:26:42]** uh let's give it a fill option a style  
**[4:26:45]** option with an object inside that says  
**[4:26:48]** object fit cover like that  
**[4:26:51]** source is going to be value  
**[4:26:53]** and that should be it all right  
**[4:26:57]** and now you can go ahead and try and  
**[4:27:00]** click on this and you can see that it  
**[4:27:01]** opens this uh cloudinary widget but if  
**[4:27:05]** you try and upload something  
**[4:27:07]** so I'm going to go into my desktop and I  
**[4:27:09]** have some pictures here so I'm going to  
**[4:27:10]** try and upload this  
**[4:27:12]** and you can see that it says upload  
**[4:27:15]** preset must be specified when when using  
**[4:27:18]** unsigned upload right here so uh it did  
**[4:27:21]** not actually succeed with uploading this  
**[4:27:23]** so you're not seeing anything here so in  
**[4:27:25]** order to fix that  
**[4:27:27]** um all we have to do is we have to  
**[4:27:29]** assign and upload preset which we left  
**[4:27:31]** empty right here  
**[4:27:33]** so I want you to go into cloudinary  
**[4:27:36]** again and you need to create a upload  
**[4:27:39]** preset so go into your settings in the  
**[4:27:42]** lower bottom corner and click on upload  
**[4:27:44]** right here and I have a couple of this  
**[4:27:47]** because I was testing around but don't  
**[4:27:48]** worry you probably won't have anything  
**[4:27:50]** except ml default here so just find add  
**[4:27:53]** upload preset function right here and  
**[4:27:56]** click on it and very important signing  
**[4:27:59]** mode must be unsigned like that and you  
**[4:28:03]** can just copy this right here and click  
**[4:28:05]** save if you have not copied it you can  
**[4:28:07]** just copy it from here so your newest  
**[4:28:09]** one is going to be at the top right here  
**[4:28:11]** and just go into your upload present and  
**[4:28:14]** paste it right here great so if you try  
**[4:28:17]** now just make sure you refresh before  
**[4:28:20]** you do this  
**[4:28:21]** so it's up to date after we added this  
**[4:28:24]** upload preset right here  
**[4:28:25]** all right  
**[4:28:27]** and let's try now  
**[4:28:29]** I'm gonna try and upload something  
**[4:28:36]** okay and I get an error because we have  
**[4:28:38]** not passed an on change function but if  
**[4:28:41]** you go into cloudinery  
**[4:28:43]** and go into Media Library  
**[4:28:48]** you can see that you have some of the  
**[4:28:50]** images that you uploaded great and these  
**[4:28:52]** are some of the default images that  
**[4:28:54]** claudinary has but you don't have to  
**[4:28:55]** focus on that so this is the image that  
**[4:28:57]** I uploaded and it's right here great so  
**[4:28:59]** just to recap  
**[4:29:01]** here on the dashboard  
**[4:29:03]** you can find your Cloud name which you  
**[4:29:05]** will use in your uh environment variable  
**[4:29:08]** right here but if you go into settings  
**[4:29:10]** right here on the bottom  
**[4:29:13]** and click on upload right here in the  
**[4:29:16]** sidebar you can find your upload presets  
**[4:29:19]** and make sure when you create an upload  
**[4:29:22]** present you can do it again make sure  
**[4:29:23]** you select unsigned here that's very  
**[4:29:25]** important and click save and then just  
**[4:29:27]** use this present name right here in the  
**[4:29:31]** prop upload preset like that and  
**[4:29:33]** everything should be just fine okay now  
**[4:29:36]** let's go back  
**[4:29:38]** into our models  
**[4:29:42]** into register model register model  
**[4:29:45]** not register model sorry rent model  
**[4:29:48]** so let's go back here and let's add some  
**[4:29:51]** values here  
**[4:29:52]** so I'm going to add a value which is  
**[4:29:54]** image SRC and I'm going to add on change  
**[4:29:57]** which is going to call  
**[4:30:00]** a value and pass it to set custom value  
**[4:30:02]** give it an ID of image SRC and value  
**[4:30:07]** like that now we need to Define this  
**[4:30:09]** image SRC value right here and for that  
**[4:30:12]** let's just use const image SRC is equal  
**[4:30:16]** to watch  
**[4:30:17]** image SRC like that I'm going to refresh  
**[4:30:21]** everything now and we're going to try  
**[4:30:22]** again  
**[4:30:27]** great so I'm going to click Airbnb my  
**[4:30:29]** home  
**[4:30:30]** I'm going to go to the fourth step I'm  
**[4:30:32]** going to click on upload  
**[4:30:34]** and I'm going to upload an image here  
**[4:30:37]** and you can see we get another error  
**[4:30:39]** you're probably familiar with this so  
**[4:30:42]** it's the same error we got when we  
**[4:30:43]** created social login it says that next  
**[4:30:45]** image does not re uh know the host name  
**[4:30:48]** rest.cloudinary.com so you can just copy  
**[4:30:50]** this uh hostname right here and go into  
**[4:30:54]** your  
**[4:30:55]** next.config.js and just paste it right  
**[4:30:58]** here in domains and after you do that  
**[4:31:00]** you have to shut down your application  
**[4:31:03]** and run it again so make sure you  
**[4:31:06]** refresh your localhost after that  
**[4:31:10]** so I'm gonna try now  
**[4:31:12]** I'm gonna click on Airbnb or home go to  
**[4:31:15]** the fourth step and try and upload an  
**[4:31:17]** image  
**[4:31:22]** great you can see it's uploaded and  
**[4:31:25]** transferred as a value right here and if  
**[4:31:27]** I want to replace it I can just click on  
**[4:31:29]** it again and let's say I want to upload  
**[4:31:31]** this image now  
**[4:31:34]** and after a couple of seconds it's going  
**[4:31:36]** to be replaced with the new image as  
**[4:31:38]** well and I can actually go back and I  
**[4:31:41]** can go forward and saved in our form  
**[4:31:43]** right here in the rent model in image  
**[4:31:46]** source value amazing amazing job you  
**[4:31:49]** successfully set up cloudinery so let's  
**[4:31:51]** just recap what we need for cloudinary  
**[4:31:53]** one more time make sure in your  
**[4:31:55]** environment variable you have the next  
**[4:31:57]** public cloudinery Cloud name which you  
**[4:31:59]** can get from the dashboard right here in  
**[4:32:02]** cloudinery so make sure you select  
**[4:32:04]** dashboard and you can copy the cloud  
**[4:32:05]** name right here and for the upload  
**[4:32:08]** present make sure you go into settings  
**[4:32:10]** right here at the lower left corner and  
**[4:32:12]** click on upload  
**[4:32:15]** and right here upload presets you can  
**[4:32:17]** create as many of them as you want just  
**[4:32:19]** make sure it's unsigned so one more time  
**[4:32:22]** if you're creating this for the first  
**[4:32:23]** time make sure you set this to be  
**[4:32:25]** unsigned like that great great job we  
**[4:32:29]** just have a couple of more steps to do  
**[4:32:31]** and we will successfully create our  
**[4:32:34]** first listing  
**[4:32:36]** so let's wrap up our rent model right  
**[4:32:40]** here we just have a couple of fields  
**[4:32:42]** left so I'm gonna go back into app  
**[4:32:45]** components models and I'm gonna select  
**[4:32:48]** rent models right here and last time we  
**[4:32:51]** finished the images Step of this model  
**[4:32:53]** so in this part we're going to create  
**[4:32:57]** the last two steps which are description  
**[4:33:00]** and price which are going to be very  
**[4:33:01]** simple because we already have all the  
**[4:33:03]** components for that so we're not gonna  
**[4:33:05]** need to create anything new so let's go  
**[4:33:07]** ahead and let's write if step is equal  
**[4:33:10]** to steps dot description in that case  
**[4:33:15]** we're going to modify the body contents  
**[4:33:17]** to a div  
**[4:33:20]** the class name of flex Flex Dash core  
**[4:33:24]** gap-8 and we're gonna give it of course  
**[4:33:27]** a heading  
**[4:33:32]** with a title of um how would you  
**[4:33:36]** describe your place question mark and a  
**[4:33:39]** subtitle of short and sweet works best  
**[4:33:44]** exclamation point like that and now if I  
**[4:33:47]** go next here next here next here and  
**[4:33:50]** next here you can see that I have this  
**[4:33:52]** how would you describe your place step  
**[4:33:54]** right here great and now just below this  
**[4:33:57]** heading I'm gonna add an input which we  
**[4:34:00]** already have but we're gonna have to  
**[4:34:01]** import it so just make sure you import  
**[4:34:03]** input from dot dot slash input slash  
**[4:34:07]** input we already have this input  
**[4:34:09]** component because we used it in our  
**[4:34:11]** register model and if you remember we  
**[4:34:14]** can now pass register and errors here  
**[4:34:16]** great  
**[4:34:18]** so all we need to register this  
**[4:34:20]** component no need for these custom  
**[4:34:21]** values or sending a value like that all  
**[4:34:24]** we have to do is the following we have  
**[4:34:25]** to give it an ID of title we have to  
**[4:34:29]** give it a label of title  
**[4:34:32]** we have to give it a disable crop which  
**[4:34:35]** is going to be controlled by is loading  
**[4:34:38]** which we don't have for now but we're  
**[4:34:40]** gonna create it we're gonna give it a  
**[4:34:42]** register  
**[4:34:43]** which we have from use form and we're  
**[4:34:46]** going to give it errors  
**[4:34:48]** from errors which we already have in use  
**[4:34:50]** form and we're going to pass in required  
**[4:34:52]** and let's just fix this is loading error  
**[4:34:54]** right here so I'm just going to create a  
**[4:34:56]** state uh right here at the beginning so  
**[4:34:59]** I'm going to write const this loading  
**[4:35:01]** set is loading  
**[4:35:04]** you state  
**[4:35:06]** and default is going to be false like  
**[4:35:08]** that so just make sure you add this your  
**[4:35:10]** state is loading here and then uh you  
**[4:35:13]** can pass it  
**[4:35:14]** in this new input right here great I'm  
**[4:35:17]** going to go ahead and open this again  
**[4:35:21]** and great we have our title right here  
**[4:35:24]** and just below that I'm going to add an  
**[4:35:26]** HR tag so we have a little divider here  
**[4:35:30]** and I'm going to copy this input and I'm  
**[4:35:32]** gonna paste it here and the second one  
**[4:35:34]** is going to have an ID of description  
**[4:35:42]** description and the label order  
**[4:35:44]** description as well uh and that's all we  
**[4:35:48]** need for that  
**[4:35:50]** like that exactly great uh and that's it  
**[4:35:54]** for our description step right here and  
**[4:35:57]** we're going to create the last step  
**[4:35:59]** which is price so if step is equal to  
**[4:36:02]** steps dot price right this year body  
**[4:36:06]** content  
**[4:36:07]** is again gonna have a div with a class  
**[4:36:10]** name of flex Flex call gap-8 and inside  
**[4:36:15]** we're gonna add another heading  
**[4:36:18]** with a title  
**[4:36:20]** of Now set your price and the subtitle  
**[4:36:26]** of how much do you charge per night like  
**[4:36:30]** that great and if I go and click next  
**[4:36:33]** you can see we have the last step right  
**[4:36:35]** here and now we're going to use this  
**[4:36:38]** input component again here and if you  
**[4:36:40]** remember our input component has a  
**[4:36:43]** special prop uh called format price  
**[4:36:46]** which we added right here so now we're  
**[4:36:48]** gonna see if we did that correctly so  
**[4:36:50]** let's go back into rent model here let's  
**[4:36:52]** give this input an ID of price a label  
**[4:36:55]** of price uh we're gonna add the prop  
**[4:36:59]** format price to it so format price like  
**[4:37:01]** this is equal to format price true like  
**[4:37:04]** that so you can write either like that  
**[4:37:05]** or you can just do this it's the same  
**[4:37:07]** thing the type is going to be number  
**[4:37:10]** disabled is also going to be controlled  
**[4:37:12]** by is loading  
**[4:37:14]** and register is going to be controlled  
**[4:37:17]** by register  
**[4:37:18]** Errors By errors  
**[4:37:20]** and it's going to be required as well  
**[4:37:23]** great so now as you can see we have our  
**[4:37:27]** price and why do we have this  
**[4:37:28]** pre-selected number one well that  
**[4:37:30]** because that's what we added right here  
**[4:37:32]** in  
**[4:37:33]** um use form default values so we added  
**[4:37:36]** price to be one by default great  
**[4:37:40]** um and now what we have to do is we have  
**[4:37:42]** to make a function of this handle submit  
**[4:37:45]** right here so first thing I'm gonna do  
**[4:37:47]** is I'm actually going to create our on  
**[4:37:49]** submit function so let's go just below  
**[4:37:52]** this on next and on back right here and  
**[4:37:55]** just below that I'm going to create a  
**[4:37:57]** function on submit so const on submit  
**[4:38:00]** it's going to be a submit Handler  
**[4:38:03]** function which you can import from react  
**[4:38:05]** hook form right here  
**[4:38:07]** great and it's going to accept field  
**[4:38:11]** values which we already have imported  
**[4:38:13]** and it's the same thing that use form  
**[4:38:16]** uses right here and it's also imported  
**[4:38:18]** from react hook form great and now what  
**[4:38:22]** we're gonna do here is we're gonna open  
**[4:38:23]** uh the beta props right here and we're  
**[4:38:27]** gonna open a function like that and  
**[4:38:29]** first thing we're going to check if we  
**[4:38:30]** are on the last step so if we if the  
**[4:38:33]** current step is not equal to steps dot  
**[4:38:36]** price so if we are not on the last step  
**[4:38:38]** in that case we're going to return on  
**[4:38:41]** next like that so  
**[4:38:43]** every time we click next we're actually  
**[4:38:46]** going to call this on submit function so  
**[4:38:48]** inside of here we're going to check  
**[4:38:49]** whether we clicked next on the last uh  
**[4:38:53]** step or if we clicked it on any of the  
**[4:38:55]** other steps great so if it isn't the  
**[4:38:58]** last step we're just gonna go forward  
**[4:38:59]** like this so it's going to load the next  
**[4:39:01]** thing but if we are on this price step  
**[4:39:05]** and click create in that case what we're  
**[4:39:08]** going to do is we're going to set is  
**[4:39:10]** loading the true which we just created  
**[4:39:12]** earlier right here so we have this uh is  
**[4:39:15]** loading State like that and we're going  
**[4:39:18]** to set this is loading to true and then  
**[4:39:20]** we're going to call axios which you can  
**[4:39:22]** import from axios right here so you can  
**[4:39:25]** import access from axis like that  
**[4:39:28]** great and we're gonna make a post call  
**[4:39:30]** the slash API Slash listings and we're  
**[4:39:33]** gonna pass in the data which we got  
**[4:39:35]** right here in this parenthesis and the  
**[4:39:37]** reason we got that data is because we're  
**[4:39:39]** going to wrap this on submit uh if you  
**[4:39:42]** remember like we did in login and  
**[4:39:43]** register with this handle submit uh  
**[4:39:46]** wrapper like that all right  
**[4:39:48]** and after we make this access postcode  
**[4:39:50]** let's add a then Arrow function in which  
**[4:39:54]** we're going to trigger a toast which you  
**[4:39:56]** can import from uh react hot toast like  
**[4:39:59]** that all right so once we get that toast  
**[4:40:02]** we're gonna write toast.success  
**[4:40:05]** this thing created exclamation point  
**[4:40:08]** like that and we're gonna call router  
**[4:40:11]** which we don't have so let's go to the  
**[4:40:13]** top right here  
**[4:40:14]** where we use rent model and let's write  
**[4:40:16]** const router is equal to use router and  
**[4:40:19]** make sure you import it from next slash  
**[4:40:21]** navigation so right use router like that  
**[4:40:24]** and make sure that your router is  
**[4:40:25]** imported from next slash navigation not  
**[4:40:28]** next slash router very important next  
**[4:40:30]** slash navigation all right and we're  
**[4:40:33]** gonna call after toast that success  
**[4:40:36]** we're going to call router that refresh  
**[4:40:38]** like that great  
**[4:40:40]** and then we're going to call reset  
**[4:40:42]** which where do we get this reset from  
**[4:40:44]** well also from this  
**[4:40:46]** um use form so when we submit the uh  
**[4:40:49]** when we submit our listing and if it's  
**[4:40:52]** successful if it's managed to create it  
**[4:40:54]** we want to reset the entire form all  
**[4:40:56]** right  
**[4:40:57]** and after this uh reset I just want to  
**[4:41:00]** reset the steps as well so I'm going to  
**[4:41:01]** write set step to be steps dot category  
**[4:41:05]** so we're going to reset the step to  
**[4:41:07]** um the first step and we're going to  
**[4:41:09]** close the model so rank model that on  
**[4:41:11]** close like that perfect and let's write  
**[4:41:15]** a DOT catch function like this we're  
**[4:41:18]** going to write those that error  
**[4:41:19]** something  
**[4:41:21]** like wrong like that  
**[4:41:24]** all right and finally  
**[4:41:27]** in this finally function all we're going  
**[4:41:29]** to do is set is loading  
**[4:41:31]** pupils like that great and now we have  
**[4:41:34]** to use this on submit uh all the way in  
**[4:41:37]** our model down here so let's go down to  
**[4:41:39]** the model and if you remember we added  
**[4:41:42]** that on submit triggers the on the next  
**[4:41:44]** function but we're not going to do that  
**[4:41:45]** so what we're actually going to do is  
**[4:41:47]** we're going to write  
**[4:41:49]** um handle submit  
**[4:41:51]** on submit like that where do we get this  
**[4:41:54]** handle submit from well we get it right  
**[4:41:56]** here  
**[4:41:57]** um from our use form the structure right  
**[4:42:00]** right here and we are going to wrap our  
**[4:42:01]** newly created on submit function here  
**[4:42:03]** great  
**[4:42:04]** and now if you actually try I'm going to  
**[4:42:08]** select here I'm gonna go next I'm  
**[4:42:09]** gonna select Croatia here I'm gonna go  
**[4:42:12]** next uh I'm gonna write a couple of  
**[4:42:14]** items right here I'm gonna click next uh  
**[4:42:17]** I'm gonna try uploading an image again  
**[4:42:19]** just to confirm that that works as it  
**[4:42:21]** should  
**[4:42:22]** so let's just wait a moment for that to  
**[4:42:25]** uh align okay we have an image and now  
**[4:42:27]** I'm gonna try and click next here and  
**[4:42:29]** you can see how it prevents us because  
**[4:42:31]** these are very simple Fields inputs  
**[4:42:34]** which we are able to control with errors  
**[4:42:35]** the previous fields are not able to be  
**[4:42:37]** controlled by errors in react hook form  
**[4:42:40]** but we can control this builds great so  
**[4:42:42]** we have to add a title which is going to  
**[4:42:43]** be test listing and we have to add our  
**[4:42:46]** description which is going to be test  
**[4:42:48]** description like that and the same thing  
**[4:42:50]** is going to be for the price like this  
**[4:42:52]** great and we get an error why well of  
**[4:42:55]** course because this endpoint which we  
**[4:42:56]** just uh pointed at uh Slash API Slash  
**[4:42:59]** listings does not exist so let's go  
**[4:43:02]** ahead and let's create that endpoint  
**[4:43:05]** I'm going to close everything uh and I'm  
**[4:43:08]** gonna go into app API and instead of  
**[4:43:12]** register in this API folder I'm going to  
**[4:43:14]** create a new folder called listings like  
**[4:43:18]** that and inside this listings I'm going  
**[4:43:20]** to create route.ps file so in our API  
**[4:43:23]** folder you should now have the register  
**[4:43:25]** folder with route.ds and the newly  
**[4:43:27]** created listings folder with route.ds  
**[4:43:30]** right here great now let's go ahead and  
**[4:43:32]** let's import some stuff so let's import  
**[4:43:35]** next response from next slash server  
**[4:43:38]** let's import Prisma from add slash app  
**[4:43:42]** slash blind slash Prisma DB  
**[4:43:45]** and let's import get current user from  
**[4:43:49]** add slash app slash actions slash get  
**[4:43:51]** current user if you remember we already  
**[4:43:53]** use this get current user in our  
**[4:43:56]** layout.tsx and this is a great thing  
**[4:43:58]** about server components and this way of  
**[4:44:00]** defining actions right here so we can  
**[4:44:02]** use this both in a component and in our  
**[4:44:05]** API if needed great so let's continue by  
**[4:44:09]** writing our post route so we're going to  
**[4:44:11]** write export  
**[4:44:13]** as synchronous function post which is  
**[4:44:16]** going to accept a request which is a  
**[4:44:18]** type of request like this  
**[4:44:20]** let's open this object and let's write  
**[4:44:23]** const current user is equal to awake get  
**[4:44:26]** current user like that we're gonna check  
**[4:44:29]** if there is no current user and in that  
**[4:44:31]** case we're going to return a next  
**[4:44:33]** response dot error like that great now  
**[4:44:36]** let's extract our body so const  
**[4:44:39]** const body is equal a weight  
**[4:44:44]** request.json like that and now let's  
**[4:44:46]** extract all of the fields which we will  
**[4:44:49]** have from our body that is title  
**[4:44:52]** description  
**[4:44:53]** image source category  
**[4:44:57]** room count bathroom count guest count  
**[4:45:02]** ion and price and you can extract all of  
**[4:45:06]** that from body right here now I'm gonna  
**[4:45:08]** iterate uh over all of these items and  
**[4:45:11]** we're gonna check whether one of this is  
**[4:45:13]** missing because all of them are required  
**[4:45:15]** and that's when we're gonna throw one  
**[4:45:16]** error so go ahead and write object dot  
**[4:45:19]** keys  
**[4:45:20]** body  
**[4:45:21]** for each  
**[4:45:23]** value which is a type of any and just  
**[4:45:26]** open an object right here sorry open a  
**[4:45:28]** function right here and we're just going  
**[4:45:29]** to check if question mark body value so  
**[4:45:33]** if any part is missing inside we're just  
**[4:45:36]** gonna throw next response that error  
**[4:45:39]** like that so I made a mistake here and  
**[4:45:42]** this iteration and throwing off next  
**[4:45:44]** response doesn't actually do anything if  
**[4:45:46]** you want to you can keep it in your code  
**[4:45:48]** or you can completely remove it from  
**[4:45:50]** your code  
**[4:45:52]** great to be  
**[4:45:54]** um and what we're going to do now uh is  
**[4:45:56]** we're actually going to create this  
**[4:45:58]** listing so go ahead and write const  
**[4:46:00]** listing  
**[4:46:02]** is equal to away  
**[4:46:03]** prisma.listing dot create  
**[4:46:06]** and inside of that we're going to open  
**[4:46:07]** the data object and I'm going to write  
**[4:46:10]** title description  
**[4:46:12]** image source  
**[4:46:14]** category room count bathroom count  
**[4:46:19]** yes count  
**[4:46:21]** location value is going to be location  
**[4:46:24]** dot value like that  
**[4:46:27]** price is going to be parse int price 10  
**[4:46:31]** like this because uh I want to ensure  
**[4:46:34]** that our price is an integer like that  
**[4:46:37]** and user ID is going to be current  
**[4:46:39]** user.id like that great and all I'm  
**[4:46:43]** gonna do is return next response  
**[4:46:47]** the Json listing like that great and  
**[4:46:51]** that should be it for our post route  
**[4:46:53]** right here let's go ahead and let's try  
**[4:46:55]** this again  
**[4:46:57]** so I'm going to collapse this a little  
**[4:46:58]** bit so we can see our Network tab right  
**[4:47:01]** here  
**[4:47:03]** and just for the sake of making sure  
**[4:47:06]** that everything is right I'm gonna  
**[4:47:08]** refresh everything  
**[4:47:09]** and I'm gonna create my listing again  
**[4:47:12]** from zero  
**[4:47:13]** all right so I'm gonna click Airbnb or  
**[4:47:15]** home I'm gonna select the category of  
**[4:47:17]** Beach  
**[4:47:18]** I'm gonna select uh Croatia from my  
**[4:47:21]** location  
**[4:47:22]** I'm gonna select three guests three  
**[4:47:25]** rooms and three bathrooms I'm gonna  
**[4:47:27]** upload a photo  
**[4:47:30]** uh all right let's choose something like  
**[4:47:33]** this  
**[4:47:37]** great I'm gonna click on next I'm gonna  
**[4:47:39]** set the title to Villa in Croatia and  
**[4:47:42]** description my description like that I'm  
**[4:47:45]** gonna click next and the price is gonna  
**[4:47:47]** be let's say 500 per night uh and now  
**[4:47:51]** let's see once we click create you can  
**[4:47:54]** see that we are able to point right here  
**[4:47:57]** and just like that we get listing  
**[4:47:59]** created success message here and if you  
**[4:48:02]** actually check the preview you can see  
**[4:48:03]** that we have created uh our listing you  
**[4:48:06]** can see how that location transferred to  
**[4:48:08]** just location value uh room count  
**[4:48:11]** price 500 everything seems to be  
**[4:48:13]** completely fine and you can actually go  
**[4:48:15]** into your mongodb and let's refresh  
**[4:48:17]** right here in listings and you can see  
**[4:48:20]** we have our first listing right here  
**[4:48:22]** along with the image source along with  
**[4:48:24]** the category with the room count  
**[4:48:26]** bathroom count gas count price location  
**[4:48:28]** value user ID title and description  
**[4:48:31]** amazing amazing job in the next part  
**[4:48:34]** we're actually going to load that  
**[4:48:36]** listing right here amazing job you  
**[4:48:38]** successfully finished the entire uh  
**[4:48:41]** model  
**[4:48:42]** great and you can go ahead and you can  
**[4:48:44]** try uh and just not fill some data so  
**[4:48:48]** I'm Gonna Fill the required ones  
**[4:48:51]** I'm going to click create and you can  
**[4:48:52]** see how we get something went wrong  
**[4:48:54]** because we actually threw an error great  
**[4:48:57]** amazing job  
**[4:49:01]** what we are going to do next is we're  
**[4:49:04]** going to load this newly created listing  
**[4:49:06]** in our database to display right here on  
**[4:49:09]** the index page and to begin doing that  
**[4:49:12]** I'm gonna close everything and I'm gonna  
**[4:49:15]** go back into app  
**[4:49:17]** layout.dsx right here and we're going to  
**[4:49:20]** wrap these children in a div which is  
**[4:49:23]** going to move it just below these items  
**[4:49:25]** here so let's go ahead and write a div  
**[4:49:27]** here  
**[4:49:31]** as in the right class name  
**[4:49:34]** pb-20  
**[4:49:35]** pt-28 like that  
**[4:49:38]** great we still can't see anything that  
**[4:49:40]** is because we have these categories so  
**[4:49:43]** let's go into our app  
**[4:49:46]** page.tsx right here great and we have  
**[4:49:50]** this function home right here and first  
**[4:49:53]** thing I want to do is I'm going to  
**[4:49:55]** remove this long div which we created at  
**[4:49:57]** the beginning of this series so what  
**[4:49:58]** we're going to do now is add our client  
**[4:50:01]** only component from dot slash components  
**[4:50:04]** slash client only and inside of that  
**[4:50:06]** we're gonna add a container which we can  
**[4:50:10]** import as well from dot slash components  
**[4:50:12]** slash container here and then we're  
**[4:50:14]** gonna write a div and we're going to  
**[4:50:16]** give it a couple of class names right  
**[4:50:18]** here so let's go ahead and write  
**[4:50:20]** pt-24 grid grid Dash whole slash one SM  
**[4:50:27]** grid Dash calls Dash 2 and the grid Dash  
**[4:50:31]** calls Dash three  
**[4:50:34]** LG grid Dash calls Dash 4 XL grid Dash  
**[4:50:39]** calls Dash 5 and 2XL grid Dash calls  
**[4:50:43]** dash six like that and we're going to  
**[4:50:46]** give it a gap of eight great and we're  
**[4:50:49]** gonna write a nib here for now which is  
**[4:50:51]** just gonna say uh my future listings  
**[4:50:55]** like that so this is where we're gonna  
**[4:50:56]** load uh our listings and if you refresh  
**[4:50:59]** you can see that we have our space for  
**[4:51:01]** my future listings right here uh and  
**[4:51:04]** what I'm going to want to do now is I  
**[4:51:05]** want to create an empty State here so  
**[4:51:07]** let's say we select a bunch of these  
**[4:51:09]** filters let's say we select the  
**[4:51:10]** countryside and in the future we select  
**[4:51:13]** some date range and the number of guests  
**[4:51:15]** and we select some country and what  
**[4:51:18]** happens if there are no listings  
**[4:51:19]** available in our database that fit the  
**[4:51:22]** criteria that user has selected well we  
**[4:51:24]** have to present them with an empty state  
**[4:51:26]** so for now what I'm going to do is I'm  
**[4:51:28]** gonna add a constant here is empty  
**[4:51:32]** I'm gonna set it to true we're gonna  
**[4:51:34]** replace that with something Dynamic  
**[4:51:35]** later and what I'm going to do is I'm  
**[4:51:37]** going to write if is empty like this and  
**[4:51:40]** we're going to return something else  
**[4:51:41]** it's also going to be wrapped in client  
**[4:51:43]** only so it doesn't mess with hydration  
**[4:51:45]** errors and wouldn't create a new  
**[4:51:47]** component called empty State like this  
**[4:51:51]** great uh and let's go into our  
**[4:51:54]** components here and let's create a new  
**[4:51:55]** file empty state.vsx  
**[4:52:01]** let's name it empty state  
**[4:52:04]** and just write the div that says empty  
**[4:52:06]** like that and let's go back into app uh  
**[4:52:10]** not in components but page.dsx right  
**[4:52:12]** here and let's import this empty state  
**[4:52:14]** from dot slash components slash empty  
**[4:52:16]** States like that  
**[4:52:22]** just wait for this to load  
**[4:52:24]** okay and we cannot see anything at the  
**[4:52:26]** moment so let's go back into components  
**[4:52:28]** and our newly created empty state right  
**[4:52:30]** here and first I want to create an  
**[4:52:32]** interface for this so go ahead and write  
**[4:52:34]** the interface empty  
**[4:52:37]** save like this and inside  
**[4:52:40]** I'm gonna write title which is an  
**[4:52:42]** optional string I'm going to write  
**[4:52:43]** subtitle which is also an optional  
**[4:52:46]** string and I'm also going to write show  
**[4:52:48]** reset  
**[4:52:49]** which is an optional Boolean like that  
**[4:52:51]** great now let's assign this props to  
**[4:52:53]** this empty state so react FC empty State  
**[4:52:57]** like that and let's just extract all of  
**[4:53:00]** this so title and let's give it the  
**[4:53:02]** default value of no exact matches like  
**[4:53:06]** that and we're going to do the same for  
**[4:53:08]** subtitles so we're going to extract  
**[4:53:09]** subtitle and give it the default value  
**[4:53:11]** of try changing  
**[4:53:14]** changing or removing some of your  
**[4:53:17]** filters  
**[4:53:21]** like that all right and lastly let's  
**[4:53:24]** extract show reset  
**[4:53:27]** like that great now let's add our router  
**[4:53:30]** so const router is able to use a router  
**[4:53:33]** and I made a mistake here so not from  
**[4:53:36]** slash router but from slash navigation  
**[4:53:39]** and of course since we are using hooks  
**[4:53:42]** inside this component let's just make  
**[4:53:43]** sure that we also add use client at the  
**[4:53:48]** top you can see how we got this warning  
**[4:53:49]** use router only works in client  
**[4:53:51]** components so let's go ahead and add use  
**[4:53:53]** client here at the top of our empty  
**[4:53:55]** state  
**[4:53:57]** and once this refreshes the error should  
**[4:53:59]** go away all right and now that we have  
**[4:54:02]** our router from next slash navigation so  
**[4:54:05]** make sure it's not from next slash  
**[4:54:07]** router it needs to be from next slash  
**[4:54:09]** navigation like that let's enter this  
**[4:54:12]** div and let's give it some class names  
**[4:54:14]** here so class name it's going to be  
**[4:54:17]** whoops  
**[4:54:19]** H dash open square brackets 60vh Plex  
**[4:54:26]** backslash call gap-2 justify Dash Center  
**[4:54:30]** and items Dash Center as well all right  
**[4:54:34]** and instead of empty right here we're  
**[4:54:36]** going to add our heading component which  
**[4:54:38]** you can import from dot slash heading  
**[4:54:40]** right here at the top because we already  
**[4:54:41]** are in the components folder and let's  
**[4:54:44]** give this a title of title which we have  
**[4:54:48]** in our props and subtitle of subtitle  
**[4:54:52]** which we also have in our props right  
**[4:54:55]** here great and you can see how that  
**[4:54:57]** looks right here great and one thing I  
**[4:54:59]** want to do is I want to add a center  
**[4:55:00]** prop that is heading which if you  
**[4:55:02]** remember we never used so far but it's  
**[4:55:04]** great that we have it because it fits  
**[4:55:05]** this case exactly as we wanted great and  
**[4:55:09]** just below that we're going to add  
**[4:55:10]** another div  
**[4:55:12]** the class name of  
**[4:55:14]** w-48 and mt-4 and inside of that we're  
**[4:55:19]** going to create a conditional that  
**[4:55:20]** depends on show reset like that so give  
**[4:55:23]** it a show research and end and open this  
**[4:55:25]** and we're going to render a button which  
**[4:55:27]** you can import again from dot slash  
**[4:55:30]** button all right I'm going to close this  
**[4:55:32]** and I'm going to give it some properties  
**[4:55:33]** so it's going to be outline and it's  
**[4:55:35]** going to have a label of remove all  
**[4:55:37]** filters like that and on click what it's  
**[4:55:41]** going to do is it's going to call the  
**[4:55:42]** router and push to an empty slash so it  
**[4:55:45]** resets all of the filters great so now  
**[4:55:48]** we have finished our empty State  
**[4:55:49]** component right here now let's go back  
**[4:55:51]** into app page.dsx right here and I want  
**[4:55:56]** to add a prop please show reset like  
**[4:55:58]** that  
**[4:56:00]** so now when we refresh this you can see  
**[4:56:02]** that we have a button uh remove all  
**[4:56:04]** filters and I want to demonstrate you so  
**[4:56:07]** I have selected Countryside let's say I  
**[4:56:09]** select Lake when I click remove all  
**[4:56:10]** filters that gets removed perfect great  
**[4:56:14]** uh what I want to do now is I want to  
**[4:56:16]** create uh an action like we did with  
**[4:56:19]** current user since home is a server  
**[4:56:20]** component we can call the database  
**[4:56:22]** directly and we won't need uh to create  
**[4:56:25]** an API call for that so let's go into a  
**[4:56:29]** actions right here and create that  
**[4:56:31]** listings.ts like that great and I wanna  
**[4:56:35]** export default async  
**[4:56:39]** function get listings like this  
**[4:56:44]** and all we will do for now is open a try  
**[4:56:47]** and catch block right here and let's  
**[4:56:50]** handle the error first so catch error  
**[4:56:53]** any  
**[4:56:55]** all we're gonna do is throw new error  
**[4:56:58]** error like that great  
**[4:57:01]** um and what we do here is we're going to  
**[4:57:04]** import Prisma first so let's go to the  
**[4:57:06]** top right here and import Prisma from  
**[4:57:09]** add slash lip slash Prisma DB like that  
**[4:57:13]** uh my bad from add slash app slash lips  
**[4:57:16]** slash Prisma DB like that a great and  
**[4:57:19]** now all we're gonna write is we're gonna  
**[4:57:22]** fetch all of our listings so go ahead  
**[4:57:23]** and write const listings is equal to  
**[4:57:26]** away  
**[4:57:27]** prisma.listing dot Point many and all  
**[4:57:31]** we're going to do is order by created at  
**[4:57:34]** descending like that and next thing  
**[4:57:38]** we're going to do is just return  
**[4:57:40]** listings like that great and that's it  
**[4:57:44]** that's all we need to fetch our listings  
**[4:57:46]** that's completely amazing we have no  
**[4:57:47]** need to create an API out what we can do  
**[4:57:50]** now is go into page right here and we  
**[4:57:52]** can import that function get listings  
**[4:57:54]** that we just created so I'm going to go  
**[4:57:56]** here and I'm gonna write const listings  
**[4:57:57]** is equal to a weight get listings from  
**[4:58:00]** dot slash actions slash get listings  
**[4:58:03]** right here at the top of course we  
**[4:58:05]** cannot use a weight inside of a  
**[4:58:07]** non-asynchronous function so just make  
**[4:58:09]** sure to mark this as a synchronous like  
**[4:58:12]** that and now listings are working great  
**[4:58:15]** and instead of is empty here what I'm  
**[4:58:17]** going to use is if listings got length  
**[4:58:19]** is equal to zero like that great  
**[4:58:24]** uh and now I'm going to refresh this  
**[4:58:26]** page and you can see that we no longer  
**[4:58:28]** show the empty State and that is because  
**[4:58:30]** our listings are not empty we have one  
**[4:58:32]** listing which we created in the previous  
**[4:58:34]** part of the tutorial so what you can do  
**[4:58:36]** now is really really cool you can  
**[4:58:38]** already go ahead uh and write  
**[4:58:41]** listings.map listing and for now let's  
**[4:58:44]** just write any like this uh  
**[4:58:46]** and you can return a div which is just  
**[4:58:50]** going to say listing that title for  
**[4:58:52]** example  
**[4:58:55]** let's just save this  
**[4:58:58]** and you can see we have our title uh  
**[4:59:01]** Villa in Croatia which I gave it right  
**[4:59:03]** now so we are successfully loading  
**[4:59:05]** listings using our server component no  
**[4:59:07]** need for an API call amazing and now  
**[4:59:11]** instead of using uh this empty div let's  
**[4:59:14]** actually use a proper component which  
**[4:59:17]** we're going to create and it's going to  
**[4:59:18]** be called a listing card like that  
**[4:59:21]** so we're going to create this new  
**[4:59:22]** component and inside of that uh first  
**[4:59:25]** thing we're going to give it is a key of  
**[4:59:27]** listing.id and then we're going to give  
**[4:59:29]** you the data of listing uh just like  
**[4:59:32]** that perfect  
**[4:59:34]** now we're going to get an error because  
**[4:59:35]** this does not exist so let's go ahead  
**[4:59:38]** and let's go into app components and  
**[4:59:40]** create a new folder called listings and  
**[4:59:43]** inside of that folder create a new file  
**[4:59:45]** uh  
**[4:59:47]** listingcard.psx like that  
**[4:59:49]** I'm just gonna name it listing card and  
**[4:59:52]** it's going to return a EMT div  
**[4:59:55]** listing card like that and now we can go  
**[4:59:58]** back into  
**[5:00:00]** page.tsx right here and just make sure  
**[5:00:02]** you import the newly created listing  
**[5:00:04]** card right here uh so import listing  
**[5:00:06]** card from dot slash components Slash  
**[5:00:08]** listings slash listing card and save the  
**[5:00:11]** file great  
**[5:00:15]** let's wait for this to load  
**[5:00:18]** great and we're gonna pass a couple of  
**[5:00:20]** more props to this listing card because  
**[5:00:22]** this listing card is going to be uh used  
**[5:00:24]** both for this initial uh index but we're  
**[5:00:27]** also going to use it in our favorites in  
**[5:00:29]** our reservations properties and trips so  
**[5:00:32]** uh it's gonna accept a different kind of  
**[5:00:34]** props alongside this data it's also  
**[5:00:37]** going to be able to show some buttons if  
**[5:00:38]** needed so let's go ahead and before we  
**[5:00:41]** begin working on that let's also fetch  
**[5:00:43]** our current user right here below this  
**[5:00:46]** listings and we already did that in  
**[5:00:48]** navbar so we can feel free to do it  
**[5:00:50]** again in the same way here so cons  
**[5:00:52]** current user is equal to await get  
**[5:00:55]** current user which you can fetch from  
**[5:00:57]** dot slash actions slash get current user  
**[5:01:00]** like that great  
**[5:01:02]** it doesn't matter if this current user  
**[5:01:04]** does not exist so we're not going to get  
**[5:01:06]** an error because if you remember in this  
**[5:01:08]** function we purposely don't throw any  
**[5:01:10]** errors uh because we don't want anything  
**[5:01:12]** to break if there is no error here if  
**[5:01:14]** there is no current user because this  
**[5:01:16]** page is available for send out users as  
**[5:01:19]** well all right and now what I'm gonna  
**[5:01:22]** add this listing card is the current  
**[5:01:24]** e-user as well  
**[5:01:28]** great great job and now let's go back  
**[5:01:31]** into components listings listing card  
**[5:01:34]** right here and let's go ahead and let's  
**[5:01:37]** write the interface for this so I'm  
**[5:01:39]** gonna go right here  
**[5:01:41]** interface listing part props and now  
**[5:01:44]** you're gonna see what kind of props  
**[5:01:46]** we're gonna accept here so first of all  
**[5:01:48]** data which is a type of listing from ad  
**[5:01:51]** slash at Prisma slash client like that  
**[5:01:54]** then we have a reservation which is  
**[5:01:57]** optional so for example we did not use  
**[5:01:59]** it now but we're going to use it in the  
**[5:02:00]** future and that's going to be a type of  
**[5:02:01]** reservation as well from at Prisma slash  
**[5:02:04]** client like that then we're gonna have a  
**[5:02:07]** prop on action which is optional and  
**[5:02:09]** it's going to accept an ID of type of  
**[5:02:11]** string and it's going to return a void  
**[5:02:14]** like that disabled is going to be an  
**[5:02:16]** optional Boolean  
**[5:02:18]** and we're gonna have action label which  
**[5:02:20]** is an optional string and we're going to  
**[5:02:22]** have action ID which is uh an optional  
**[5:02:26]** uh string as well and current user which  
**[5:02:31]** now uh we could also remember uh we  
**[5:02:34]** sanitize our user so we could  
**[5:02:35]** technically write a user from Prisma  
**[5:02:37]** client but if you remember we are  
**[5:02:39]** sending some non-sanitized data like  
**[5:02:41]** date inside client components we cannot  
**[5:02:44]** do that so instead of using user I'm  
**[5:02:46]** going to import save user which we  
**[5:02:48]** created the types for and we are also  
**[5:02:51]** later going to create safe listing and  
**[5:02:53]** safe reservation as well but that's  
**[5:02:55]** that's for a later job to do uh great  
**[5:02:57]** and we're also going to add a pipe here  
**[5:03:00]** now so we fix any uh server errors all  
**[5:03:03]** right I'm just going to refresh this  
**[5:03:05]** right here  
**[5:03:06]** great and now we can assign this props  
**[5:03:09]** right here so go ahead and write  
**[5:03:10]** react.fc  
**[5:03:12]** listing card props  
**[5:03:15]** and just extract all of these values  
**[5:03:18]** here so data  
**[5:03:19]** reservation  
**[5:03:21]** on action disabled  
**[5:03:24]** action label action ID  
**[5:03:27]** and  
**[5:03:29]** current user just like that  
**[5:03:33]** all right and now inside of that first  
**[5:03:36]** let's get our router which we will also  
**[5:03:38]** need for this const router is equal to  
**[5:03:40]** use  
**[5:03:41]** router which you can import from next  
**[5:03:43]** slash navigation and since we are using  
**[5:03:46]** router also make sure that you go to the  
**[5:03:48]** top and import this listing card as use  
**[5:03:51]** client so go ahead and write use client  
**[5:03:54]** like this perfect  
**[5:03:56]** and now we can use router inside of that  
**[5:03:59]** if you didn't find use client you're  
**[5:04:01]** probably going to get an error for using  
**[5:04:02]** uh use router here  
**[5:04:05]** all right and below that we're also  
**[5:04:07]** going to need to use our hook use  
**[5:04:09]** countries so go ahead and write cons and  
**[5:04:12]** we're going to extract get by value from  
**[5:04:16]** views countries like that and you can  
**[5:04:18]** import use countries from ad slash app  
**[5:04:21]** slash hooks Slash use countries just  
**[5:04:24]** like that and let's just order this so  
**[5:04:26]** it's nice and neat like that all right  
**[5:04:28]** and now that we have these two hooks  
**[5:04:30]** first let's actually get our full  
**[5:04:32]** location because if you go into our  
**[5:04:34]** database you can see that the only thing  
**[5:04:35]** we store regarding location is location  
**[5:04:38]** value so we don't store latitude and  
**[5:04:41]** longitude we don't store the flag we  
**[5:04:42]** don't store the region we don't store  
**[5:04:43]** the name of the country we only store  
**[5:04:45]** location value and that is the safe  
**[5:04:48]** space on the database so we don't have  
**[5:04:49]** to work with objects there if if there's  
**[5:04:52]** no need to so what we can do here is  
**[5:04:54]** write const location  
**[5:04:56]** is equal to get by value and inside of  
**[5:05:01]** that we're going to pass data dot  
**[5:05:02]** location value like that beautiful all  
**[5:05:06]** right  
**[5:05:06]** and uh now I'm gonna write a function  
**[5:05:09]** called handle cancel which we will use  
**[5:05:11]** in trips reservations uh and other types  
**[5:05:15]** of uh listing card modifications that  
**[5:05:18]** this component will have depending on  
**[5:05:20]** where we are importing it so I'm gonna  
**[5:05:22]** write const uh handle cancel which is a  
**[5:05:25]** use callback  
**[5:05:31]** like that and inside of that is going to  
**[5:05:34]** accept an event which is a type of  
**[5:05:36]** react. mouse event  
**[5:05:39]** which accepts HTML button element  
**[5:05:44]** like that  
**[5:05:46]** and inside of that we're gonna use this  
**[5:05:48]** to stop propagation so e dot stop  
**[5:05:51]** propagation like that and what we're  
**[5:05:54]** gonna do next is we're gonna check if  
**[5:05:57]** the current card is disabled so if  
**[5:05:59]** disabled in that case uh we're going to  
**[5:06:02]** just break and return the function  
**[5:06:03]** otherwise we're going to call on action  
**[5:06:06]** question mark and execute it like this  
**[5:06:08]** because on action could be undefined and  
**[5:06:11]** just make sure that you add the  
**[5:06:14]** dependency array right here  
**[5:06:16]** so just after this you can add a  
**[5:06:19]** dependency array which is going to use  
**[5:06:21]** on action like this  
**[5:06:24]** and let's see what are the errors here  
**[5:06:27]** so I made a mistake HTML button element  
**[5:06:29]** like this uh and on action of course you  
**[5:06:32]** need to accept the action ID grade and  
**[5:06:36]** we also need to use that action ID just  
**[5:06:39]** like that and let's see what's the error  
**[5:06:41]** of the action ID  
**[5:06:43]** okay so we can fix this easily by just  
**[5:06:46]** assigning an empty value the default of  
**[5:06:49]** action ID just like that and let's see  
**[5:06:51]** what is the errors here so we are  
**[5:06:53]** missing another prop disabled great  
**[5:06:57]** and I'm just going to collapse this like  
**[5:07:00]** this okay great so now we have our  
**[5:07:03]** handle cancel function which stops the  
**[5:07:05]** propagation uh returns or breaks the  
**[5:07:07]** function if the listing card is disabled  
**[5:07:10]** and then close the on action if it  
**[5:07:12]** exists using this question mark Dot and  
**[5:07:15]** execution right here and passes the  
**[5:07:17]** action ID and we fix the type error by  
**[5:07:19]** giving it a default value of an empty  
**[5:07:21]** string right here in props great so we  
**[5:07:24]** have our handle cancel function right  
**[5:07:26]** here so next thing we're going to write  
**[5:07:28]** is a constant for our prices so go ahead  
**[5:07:30]** and write cons price is equal to use  
**[5:07:33]** memo  
**[5:07:34]** which you can import from react the same  
**[5:07:36]** way we did with use callback right here  
**[5:07:39]** all right  
**[5:07:40]** and this use memo is going to have a  
**[5:07:43]** dependency array so don't forget to add  
**[5:07:44]** that right here and let's just write if  
**[5:07:47]** reservation so if we have a reservation  
**[5:07:50]** in that case we're going to use the  
**[5:07:51]** reservation price which is going to be  
**[5:07:53]** return reservation that total price like  
**[5:07:56]** that otherwise plug in the return data  
**[5:07:59]** dot price and don't forget the  
**[5:08:01]** dependency array in which we will use  
**[5:08:03]** reservation and data dot price great  
**[5:08:07]** great job and now I'm going to create a  
**[5:08:09]** constant for our reservation date so if  
**[5:08:12]** we are using this listing in reservation  
**[5:08:13]** we want to display from N2 or start and  
**[5:08:16]** end the date and we're going to use that  
**[5:08:17]** using this constant so const reservation  
**[5:08:22]** data is equal to use memo as well  
**[5:08:25]** don't forget the dependency array at the  
**[5:08:28]** bottom  
**[5:08:29]** and we're going to write if there is no  
**[5:08:32]** reservation the reservation date is  
**[5:08:34]** going to be null so make sure you return  
**[5:08:37]** null like that otherwise we're gonna  
**[5:08:39]** Define our start and end variables so  
**[5:08:42]** constart is equal new date reservation  
**[5:08:45]** dot start date  
**[5:08:47]** and end is going to be new date  
**[5:08:50]** reservation dot end date like that  
**[5:08:53]** perfect uh and what we're going to  
**[5:08:55]** return uh is a date FNS function so  
**[5:08:58]** let's go into our terminal to install  
**[5:09:00]** that package so I'm just going to close  
**[5:09:01]** this right here and write npm install  
**[5:09:03]** date Dash FNS like that let's wait a  
**[5:09:07]** moment for this to install  
**[5:09:13]** great and now we can go ahead and npm  
**[5:09:15]** run Dev your project again and when you  
**[5:09:17]** run npm run Dev make sure that you  
**[5:09:19]** refresh your localhost so everything you  
**[5:09:21]** see is up to date great and in order to  
**[5:09:24]** continue let's just go to the top right  
**[5:09:25]** here and I'm going to import  
**[5:09:27]** format from date Dash FNS like that so  
**[5:09:31]** make sure you import uh format from the  
**[5:09:34]** FNS which we're going to use here in the  
**[5:09:36]** reservation date so what we're going to  
**[5:09:38]** do is we're going to return  
**[5:09:40]** an open template literal strings because  
**[5:09:43]** we're going to use some objects here  
**[5:09:44]** like this so open that and write format  
**[5:09:48]** and inside of that you start and the  
**[5:09:51]** format we're going to use is PP which  
**[5:09:53]** creates the look of the data that we  
**[5:09:56]** want and just outside of these curly  
**[5:09:58]** brackets right here I want to uh to give  
**[5:10:01]** a space give a dash and give another  
**[5:10:03]** space and then open this object again  
**[5:10:05]** and we're going to write format and in  
**[5:10:08]** the exact same way so we're gonna get  
**[5:10:10]** say something like format uh we're gonna  
**[5:10:13]** say something like reservation data is  
**[5:10:14]** uh from March 3rd 2023 till March 5th  
**[5:10:19]** 2023 and now let's fill this dependency  
**[5:10:22]** array with reservation like that that is  
**[5:10:24]** the only thing we need inside perfect  
**[5:10:27]** and now we can go on to styling our div  
**[5:10:30]** all right here so I'm just going to  
**[5:10:31]** remove the inner content and I'm going  
**[5:10:33]** to start giving this some class names  
**[5:10:35]** right here so we're going to say  
**[5:10:38]** um pull Dash span-1 cursor Dash pointer  
**[5:10:43]** and group like that and this main div is  
**[5:10:46]** also going to have on click which is  
**[5:10:48]** going to be a narrow function and what  
**[5:10:50]** it's going to do is push so rather the  
**[5:10:52]** push and open template literal strings  
**[5:10:55]** inside and write Slash listings slash  
**[5:10:58]** open this special object and write  
**[5:11:00]** data.id so when we click on this listing  
**[5:11:03]** card we're going to redirect it to a  
**[5:11:05]** single view of that listing which we  
**[5:11:07]** will create now uh sorry which we will  
**[5:11:09]** create later this is for now a 404 page  
**[5:11:13]** great and now inside of that let's  
**[5:11:16]** create another div and we're going to  
**[5:11:18]** give it a last name  
**[5:11:20]** uh of Plex Flex slash call Gap Dash 2  
**[5:11:24]** and  
**[5:11:25]** wool like that and inside of that we're  
**[5:11:28]** going to create another div with the  
**[5:11:31]** following class names so inside we're  
**[5:11:33]** going to write aspect Dash Square W Dash  
**[5:11:37]** full relative  
**[5:11:39]** overflow Dash hidden and around that  
**[5:11:42]** Dash Excel like that and inside of that  
**[5:11:45]** we're going to use the next image  
**[5:11:47]** component so we're going to write image  
**[5:11:50]** like this  
**[5:11:54]** and you can import image from next slash  
**[5:11:57]** image right here at the top next slash  
**[5:12:00]** image oh great and let's give this uh an  
**[5:12:04]** ALT of listing let's give this a source  
**[5:12:07]** of data dot image SRC and a class name  
**[5:12:11]** is gonna have object Dash cover  
**[5:12:15]** H dash full W Dash full group  
**[5:12:19]** our scale  
**[5:12:23]** 110 and Trend position like death  
**[5:12:26]** beautiful so let's wait and refresh the  
**[5:12:30]** page to see uh if anything is visible uh  
**[5:12:33]** all right so we have a an error here  
**[5:12:36]** let's see what that is for okay so we  
**[5:12:38]** are missing one prop from this image  
**[5:12:39]** what we have to do is add fill as well  
**[5:12:43]** great and let's refresh now  
**[5:12:46]** to see our image source in action and  
**[5:12:49]** basically what group Dash hover scale  
**[5:12:52]** 110 means is that when we hover on this  
**[5:12:56]** group div right here so when we hover on  
**[5:12:58]** any part of our listing card we're going  
**[5:13:00]** to enlarge this image right here  
**[5:13:06]** and just like that you can see our image  
**[5:13:08]** loaded and you can see how when I hover  
**[5:13:09]** it has a very cool zoom in effect  
**[5:13:13]** beautiful all right uh what we're gonna  
**[5:13:17]** do next is we're gonna add a heart  
**[5:13:19]** button right here at the top so in order  
**[5:13:22]** to do that let's just go below our image  
**[5:13:24]** here and let's write a div and let's  
**[5:13:27]** give it a class name of absolute top  
**[5:13:30]** Dash three and write Dash three and  
**[5:13:33]** inside of that we're gonna use a new  
**[5:13:35]** component called heart button so go  
**[5:13:37]** ahead and write hard button like this  
**[5:13:43]** and just give it some props so it's  
**[5:13:45]** going to have a listing ID which we will  
**[5:13:48]** get from data.id and it's going to have  
**[5:13:50]** current user from current user uh like  
**[5:13:55]** that great uh and now we're gonna get an  
**[5:13:57]** error because this hard button does not  
**[5:13:59]** exist so let's go  
**[5:14:01]** um into components  
**[5:14:03]** and let's just uh create a new component  
**[5:14:06]** right here art button the PSX like that  
**[5:14:15]** so hard button  
**[5:14:18]** it's just gonna return a bit for now  
**[5:14:23]** great now let's go back into components  
**[5:14:27]** listings listing card  
**[5:14:29]** and let's import heart button from dot  
**[5:14:32]** dot slash heart button and you can save  
**[5:14:34]** the file  
**[5:14:36]** and the error should go away  
**[5:14:39]** and now we can go back into hard button  
**[5:14:41]** and we can start doing some work here so  
**[5:14:43]** first things first let's define this as  
**[5:14:45]** use client component at the top and  
**[5:14:48]** let's write the interface so interface  
**[5:14:50]** part button rocks it's gonna have a  
**[5:14:53]** listing ID which is a type of string and  
**[5:14:56]** it's going to have a current user which  
**[5:14:58]** is optional and it's going to use Save  
**[5:15:00]** user from dot dot slash types uh pipe  
**[5:15:04]** null just like this great and now let's  
**[5:15:08]** assign this props here so react FC  
**[5:15:11]** Parts button props  
**[5:15:14]** extract the functions here so listing ID  
**[5:15:16]** which is a type of string uh my bad  
**[5:15:19]** suggest listing ID and current user like  
**[5:15:23]** that nice uh all right and now we're  
**[5:15:27]** gonna have to create a uh well actually  
**[5:15:29]** we're not going to create anything for  
**[5:15:31]** now uh we will later create a hook which  
**[5:15:33]** will control this hard button uh but  
**[5:15:36]** what will what we will do for now is  
**[5:15:37]** we're going to hard code this so we're  
**[5:15:39]** gonna write const has favorited people's  
**[5:15:42]** and cons toggle favorite  
**[5:15:45]** it's just going to be an empty function  
**[5:15:47]** like this and we're going to modify this  
**[5:15:49]** later to actually do some job inside  
**[5:15:52]** great now let's go inside this div right  
**[5:15:55]** here and let's give it an on click  
**[5:15:58]** on click is going to be toggle favorite  
**[5:16:00]** which you can already guess later this  
**[5:16:02]** is going to be an actual function when  
**[5:16:03]** we create an API for that and now let's  
**[5:16:06]** just write the class name  
**[5:16:08]** which is relative  
**[5:16:10]** power opacity Dash 80.  
**[5:16:13]** transition and cursor Dash pointer all  
**[5:16:17]** right and now what we're going to write  
**[5:16:20]** inside of that is AI outline heart  
**[5:16:24]** which you can import from react Dash  
**[5:16:28]** icons slash AI right here at the top  
**[5:16:31]** and this is a cell closing tab and let's  
**[5:16:33]** give it a size of 28 and let's give it a  
**[5:16:37]** class name of pill Dash White  
**[5:16:41]** absolute minus top minus open square  
**[5:16:44]** brackets to pixel and minus right minus  
**[5:16:47]** open square brackets again two pixels  
**[5:16:50]** again  
**[5:16:51]** and if you save the file uh it should  
**[5:16:55]** actually show up here yep so it's right  
**[5:16:57]** here I accidentally clicked on the  
**[5:16:58]** listing so when I go back into my index  
**[5:17:02]** page which will show all of the listings  
**[5:17:04]** you can see a nice little white outlined  
**[5:17:06]** heart right here at the top great and  
**[5:17:09]** what I want to do next is create a AI  
**[5:17:13]** fill heart component just below that  
**[5:17:15]** which you can also import from react  
**[5:17:18]** Dash icons slash AI inside it's also a  
**[5:17:21]** safe closing tab it's gonna have a size  
**[5:17:23]** of 24  
**[5:17:25]** and a class name is going to be dynamic  
**[5:17:28]** so we're going to write has favorited  
**[5:17:30]** which of course for now is false by  
**[5:17:33]** default but later it's going to be  
**[5:17:34]** dynamic and so if we have favorites this  
**[5:17:37]** listing the color we're going to give it  
**[5:17:39]** is fill Dash rows-500 otherwise it's  
**[5:17:42]** going to be fill Dash neutral Dash 500  
**[5:17:46]** 70 like this great so you can see how  
**[5:17:50]** now it's a grayish color because we used  
**[5:17:53]** an opacity on this neutral 500 color  
**[5:17:56]** right here so just make sure that it has  
**[5:17:59]** favorited we use fill Rose 500 otherwise  
**[5:18:02]** we use fill bash neutral Dash 500 slash  
**[5:18:05]** 70 like that and if you want to play  
**[5:18:07]** around you can just modify this has  
**[5:18:09]** favorited to true for example and you  
**[5:18:11]** will see how it changes to a nice red  
**[5:18:14]** color so let's just change this to false  
**[5:18:17]** for now  
**[5:18:18]** great all right uh and and now let's go  
**[5:18:22]** back into listing card because we  
**[5:18:25]** finished this hard button component so  
**[5:18:26]** we can go back into listings listing  
**[5:18:28]** card right here uh and let's continue  
**[5:18:30]** our work uh so outside this uh heart  
**[5:18:34]** button and outside of this div aspect  
**[5:18:37]** Square which handles the image uh create  
**[5:18:40]** a new div which is going to have a class  
**[5:18:43]** name  
**[5:18:44]** of font class semi bold text LG  
**[5:18:48]** and we're gonna pass it a location  
**[5:18:50]** question mark dot region and we're going  
**[5:18:53]** to add a comma we're gonna open an  
**[5:18:55]** object again and write location question  
**[5:18:57]** mark dot label like that  
**[5:19:02]** so let's just wait a moment for this to  
**[5:19:04]** refresh and you can see how it says  
**[5:19:05]** Europe Croatia right here nice and below  
**[5:19:08]** that we're going to create another div  
**[5:19:10]** with a class name of font light that's  
**[5:19:13]** Dash neutral Dash 500 what this is going  
**[5:19:17]** to do is it's going to render our  
**[5:19:18]** reservation date if it exists otherwise  
**[5:19:21]** it's going to show the category of this  
**[5:19:23]** listing so go ahead and write  
**[5:19:24]** reservation date pipe pipe data dot  
**[5:19:29]** category like this  
**[5:19:31]** so in our case we're going to show Beach  
**[5:19:33]** we're going to show the category because  
**[5:19:34]** our reservation date does not exist  
**[5:19:36]** because we return the null if there is  
**[5:19:38]** no reservation passed and if you  
**[5:19:40]** remember we are not working with  
**[5:19:42]** reservations yet so we just prepared  
**[5:19:44]** this for the future uh when we need it  
**[5:19:46]** all right uh and uh just below that  
**[5:19:49]** let's create another the class name  
**[5:19:53]** Lex Flex Dash row items Dash Center and  
**[5:19:56]** GAP dash one  
**[5:19:58]** like that and inside of that create  
**[5:20:00]** another div with a last name  
**[5:20:04]** of a font semi bold  
**[5:20:07]** and just write a dollar sign space and  
**[5:20:11]** give it a price we created this price  
**[5:20:14]** constant right here so we either use  
**[5:20:16]** reservation price or we use the listing  
**[5:20:18]** price from the data like that great and  
**[5:20:22]** you can save that so you can see how  
**[5:20:23]** that looks  
**[5:20:25]** and adjust below this div inside below  
**[5:20:28]** this price div we're going to create  
**[5:20:30]** another div which  
**[5:20:34]** sorry we're not going to create a div  
**[5:20:35]** we're going to create a conditional here  
**[5:20:37]** so just below price they create a  
**[5:20:40]** question mark sorry exclamation point  
**[5:20:42]** reservation and end and open parenthesis  
**[5:20:46]** here and we're going to write in div  
**[5:20:50]** give it a class name of font dash light  
**[5:20:54]** and just write night with  
**[5:20:58]** great great job  
**[5:21:00]** uh only the only thing that's left is  
**[5:21:02]** just outside of this div which holds our  
**[5:21:05]** price right here uh to create uh another  
**[5:21:09]** conditional on action and an action  
**[5:21:12]** label so I'm just going to Center this  
**[5:21:14]** so you can see like this and then action  
**[5:21:16]** label and end and open another  
**[5:21:18]** parenthesis and we're gonna just write a  
**[5:21:20]** button here which you can import uh from  
**[5:21:23]** dot dot slash button right here the same  
**[5:21:26]** way with heart button  
**[5:21:28]** great and it is a self-closing tab so  
**[5:21:30]** what I'm going to write inside is I'm  
**[5:21:31]** going to give it a disabled prop which  
**[5:21:34]** is going to be controlled by uh whether  
**[5:21:35]** the general card is disabled it's going  
**[5:21:38]** to be a small button and label is going  
**[5:21:40]** to be action label  
**[5:21:42]** and on click it's just going to be  
**[5:21:44]** handle  
**[5:21:45]** cancel like that great and we're not  
**[5:21:48]** going to see anything now because again  
**[5:21:50]** we're not working with reservations but  
**[5:21:52]** I'm gonna remind you of this when we  
**[5:21:54]** start working with reservations uh  
**[5:21:57]** beautiful  
**[5:21:58]** and what you can do now is try and  
**[5:22:01]** create another listing to see how it  
**[5:22:03]** looks so I'm just going to click Airbnb  
**[5:22:04]** or home and I'm going to choose a  
**[5:22:06]** Countryside listing for this and let's  
**[5:22:08]** say we want to place it in Sweden like  
**[5:22:11]** this I'm gonna add a random number of  
**[5:22:13]** guests and bathrooms and I'm gonna  
**[5:22:16]** upload an image that looks like a  
**[5:22:18]** Countryside for example so let's go  
**[5:22:21]** ahead and let's find something here uh I  
**[5:22:24]** think this looks nice  
**[5:22:26]** yeah this looks great all right so let's  
**[5:22:29]** wait a second for this to upload great  
**[5:22:32]** and once it's uploaded let's just wait a  
**[5:22:35]** moment uh until it's appended here great  
**[5:22:39]** and I'm gonna click next I'm gonna give  
**[5:22:40]** you the title of villa in Sweden  
**[5:22:43]** Countryside and a description of my  
**[5:22:46]** description and let's click next and  
**[5:22:49]** let's give it I don't know a thousand  
**[5:22:50]** dollars per night it's very expensive  
**[5:22:52]** and just like that you can see how it  
**[5:22:54]** immediately updated because of our  
**[5:22:57]** server component and it's right here  
**[5:22:59]** amazing amazing job in the next part of  
**[5:23:01]** the tutorial we're gonna enable  
**[5:23:03]** favoriting of our listing right here and  
**[5:23:07]** we're gonna create an individual view  
**[5:23:09]** for each of these listings great job  
**[5:23:12]** let's continue and let's create the  
**[5:23:15]** routes for our favorite system right  
**[5:23:18]** here so I'm gonna go ahead and close  
**[5:23:21]** everything here and let's go into app  
**[5:23:24]** API and let's create a new folder called  
**[5:23:28]** favorites great and inside of that let's  
**[5:23:32]** create a new folder called square  
**[5:23:36]** brackets and inside of that write  
**[5:23:38]** listing ID with a capital I so I  
**[5:23:43]** accidentally deleted it so just like  
**[5:23:44]** this listing ID  
**[5:23:46]** great and inside of that folder you're  
**[5:23:49]** going to create a new file a route.ts so  
**[5:23:52]** the structure is API favorites slash  
**[5:23:55]** listing ID and inside of that route.ds  
**[5:23:58]** great so let's import  
**[5:24:03]** next response from next Dash server like  
**[5:24:07]** that and let's import get current user  
**[5:24:10]** Chrome add slash app slash action slash  
**[5:24:13]** get current user and let's import Prisma  
**[5:24:15]** uh from App slash app slash lib slash  
**[5:24:20]** Charisma VB like that great now let's  
**[5:24:24]** write the interface for our parameters  
**[5:24:27]** so interface I parents is going to be  
**[5:24:31]** listing ID question mark string like  
**[5:24:36]** this great and now let's export nipple  
**[5:24:39]** asynchronous function host  
**[5:24:42]** so I made a mistake here and instead of  
**[5:24:45]** export default it should just be export  
**[5:24:47]** a synchronous function post I'm going to  
**[5:24:49]** catch this error later in the video and  
**[5:24:51]** fix it or if you want to you can fix it  
**[5:24:53]** now  
**[5:24:55]** the request is going to be a type of  
**[5:24:57]** request  
**[5:25:01]** like that and we're also going to  
**[5:25:03]** extract parents  
**[5:25:06]** and a type of Paramus is going to be eye  
**[5:25:09]** patterns like this great now we can go  
**[5:25:12]** ahead and open this and first let's get  
**[5:25:14]** our current user so cons current user is  
**[5:25:17]** equal to await get current user just  
**[5:25:20]** like that now let's check if there is a  
**[5:25:22]** current user so if there isn't a current  
**[5:25:25]** user in that case we're going to return  
**[5:25:27]** uh next next response that error like  
**[5:25:32]** that nice now let's extract the listing  
**[5:25:36]** ID from our parameters so const listing  
**[5:25:39]** ID is equal to parents just like that  
**[5:25:43]** great now let's check the type of this  
**[5:25:45]** listing ID so if there is no listing ID  
**[5:25:48]** or if type of listing ID is not equal to  
**[5:25:52]** string  
**[5:25:54]** in that case we can throw new error  
**[5:25:58]** invalid ID just like that great now  
**[5:26:03]** let's create our favorite ideas array so  
**[5:26:05]** we're going to write let  
**[5:26:06]** favorite  
**[5:26:08]** IDs  
**[5:26:10]** is equal to an array in which we're  
**[5:26:13]** going to spread current uh sorry we're  
**[5:26:16]** going to spread open parenthesis  
**[5:26:19]** current user dot favorite IDs Pi pipe  
**[5:26:24]** Square empty array just like that great  
**[5:26:28]** and now below that we're going to push  
**[5:26:30]** the new listing ID inside so we're going  
**[5:26:33]** to write favorite  
**[5:26:35]** ids.push listing ID from this parameters  
**[5:26:39]** that we got right here great and now  
**[5:26:42]** we're gonna update user so we're going  
**[5:26:44]** to write const user is equal to 08  
**[5:26:47]** prisma.user.update where  
**[5:26:51]** ID is equal  
**[5:26:53]** to the current user.id  
**[5:26:56]** and weight of is equal to favorite IDs  
**[5:27:00]** like this so this is a shorthand of  
**[5:27:03]** favorite IDs favorite IDs you can either  
**[5:27:05]** write it like this or you can just write  
**[5:27:07]** it like that great and what I want to do  
**[5:27:11]** at the end is just return next response  
**[5:27:15]** dot jsonuser like that great and why we  
**[5:27:19]** are while we are in here uh what we can  
**[5:27:22]** do is we can create a delete function as  
**[5:27:26]** well  
**[5:27:27]** so let's go ahead and let's write our  
**[5:27:31]** delete function export  
**[5:27:35]** synchronous function  
**[5:27:39]** delete like this which also has a  
**[5:27:41]** request  
**[5:27:43]** and parameters as well so let's extract  
**[5:27:46]** params and let's give this uh the very  
**[5:27:49]** same interface so parents is equal to I  
**[5:27:53]** runs just like that great and inside of  
**[5:27:57]** that we're gonna do the very same thing  
**[5:27:58]** we're going to get our current user so  
**[5:28:00]** write cons  
**[5:28:02]** current user is equal to a weight get  
**[5:28:05]** current user like that  
**[5:28:08]** if there is no current user  
**[5:28:10]** we're going to return next response  
**[5:28:13]** error like this great now we're going to  
**[5:28:17]** check uh now we're gonna extract our  
**[5:28:20]** listing ID from params like that  
**[5:28:25]** and every if there is no listing ID or  
**[5:28:27]** if typo listing ID is not string in that  
**[5:28:31]** case we're just gonna throw new error  
**[5:28:34]** uh invalid ID like that great and now  
**[5:28:40]** let's just modify the favorite like this  
**[5:28:42]** we're gonna write let favorite IDs again  
**[5:28:45]** uh and inside we're gonna do the very  
**[5:28:48]** same thing uh with it here  
**[5:28:51]** so we're going to spread open  
**[5:28:52]** parenthesis inside of that right current  
**[5:28:56]** user.favorite  
**[5:28:58]** ids.5 empty array just like that and now  
**[5:29:03]** we're gonna write favorite IDs is equal  
**[5:29:05]** to favorite  
**[5:29:07]** ids.filter find the ID and we're going  
**[5:29:11]** to remove the ID that matches the  
**[5:29:15]** listing ID just like that great and all  
**[5:29:19]** that's left is to update the user so go  
**[5:29:21]** ahead and write const user is equal to  
**[5:29:23]** 08 prisma.user.update  
**[5:29:26]** and inside we're gonna find the user by  
**[5:29:29]** ID using current euser.id and the data  
**[5:29:32]** we're going to pass is our favorite ID  
**[5:29:34]** is the same way we did above great and  
**[5:29:39]** just return  
**[5:29:41]** nextresponse dot jsonuser like that the  
**[5:29:45]** same way we did right here great so now  
**[5:29:47]** we have a post and delete functions for  
**[5:29:51]** our favorites listing ID so what we can  
**[5:29:54]** go and create next is a hook that is  
**[5:29:57]** going to call this route so go into  
**[5:29:59]** Hooks and create a new hook called use  
**[5:30:01]** favorite dot DS like that all right and  
**[5:30:06]** inside of that let's import axis from  
**[5:30:09]** axis  
**[5:30:11]** let's import use router from next slash  
**[5:30:14]** navigation  
**[5:30:16]** let's import use callback and use Memo  
**[5:30:21]** from react  
**[5:30:22]** and let's import post  
**[5:30:25]** from react dashboard post like that  
**[5:30:29]** perfect now let's also import save user  
**[5:30:32]** from dot dot slash types or you can use  
**[5:30:36]** the app abbreviation like this I'm going  
**[5:30:39]** to switch to this great  
**[5:30:43]** uh and also import use login models so  
**[5:30:46]** import use login model you can import  
**[5:30:48]** that from dot Slash use login model  
**[5:30:51]** great now let's write the interface for  
**[5:30:53]** this hook so interface I use favorite  
**[5:30:57]** like that it's going to have a listing  
**[5:31:00]** ID which is a type of string and the  
**[5:31:02]** current user which is optional type of  
**[5:31:04]** Saved user or null like that great now  
**[5:31:08]** let's write our hook so go ahead and  
**[5:31:11]** write const use favorite  
**[5:31:14]** and you can destructure a listing ID and  
**[5:31:18]** current user  
**[5:31:20]** and just give it the props of I use  
**[5:31:23]** current  
**[5:31:25]** uh my bad I use favorite like that  
**[5:31:29]** basically this one right here  
**[5:31:32]** great now let's go ahead and open this  
**[5:31:36]** hook right here and let's add our router  
**[5:31:38]** here  
**[5:31:39]** so router is when we use router which we  
**[5:31:42]** have imported from next slash navigation  
**[5:31:44]** great now let's import login model  
**[5:31:47]** from use login model like that and let's  
**[5:31:51]** write our has favorited constant here so  
**[5:31:54]** const has favorite 10 is going to be a  
**[5:31:57]** use memo like that  
**[5:32:01]** don't forget to add the dependency array  
**[5:32:03]** right here and first we're going to get  
**[5:32:05]** the list so accounts list is equal to  
**[5:32:07]** current user question mark dot favorite  
**[5:32:09]** IDs pipe pipe empty array like that so  
**[5:32:12]** we don't get an error if there is no  
**[5:32:14]** current user or if they uh there is no  
**[5:32:17]** favorite IDs array and all we want to do  
**[5:32:20]** is return list that includes  
**[5:32:23]** uh listing ID like that and let's fill  
**[5:32:27]** the dependency array with current user  
**[5:32:29]** uh and what we are missing we are  
**[5:32:32]** missing listing AP so  
**[5:32:35]** print user and listing ID just like that  
**[5:32:37]** amazing amazing job great now let's  
**[5:32:40]** write our function to toggle favorite on  
**[5:32:42]** and off so I'm gonna go ahead and write  
**[5:32:45]** const toggle favorite  
**[5:32:48]** it's going to be a use callback  
**[5:32:50]** and it's going to be an asynchronous  
**[5:32:52]** function uh which uh is an arrow  
**[5:32:56]** function like this and just don't forget  
**[5:32:57]** to write the dependency array right here  
**[5:32:59]** uh great and now let's go ahead and  
**[5:33:03]** let's expand that like this and let's  
**[5:33:06]** give this uh uh an events parameter  
**[5:33:10]** which is a react without mouse event  
**[5:33:13]** which handles HTML div elements just  
**[5:33:17]** like that so this is the only parameter  
**[5:33:19]** we're going to have and inside of this  
**[5:33:21]** function first things first we're going  
**[5:33:23]** to stop the propagation so e dot stop  
**[5:33:25]** propagation like that then we're going  
**[5:33:27]** to check if we have the current user so  
**[5:33:29]** if there is no current user we're going  
**[5:33:32]** to return very important to return this  
**[5:33:34]** so write return login model dot unopen  
**[5:33:38]** like that so if we are not signed in and  
**[5:33:40]** we attempt to like something uh we will  
**[5:33:43]** open the login model instead otherwise  
**[5:33:45]** we're going to open a try and catch  
**[5:33:47]** block we're going to write let request  
**[5:33:50]** like this because we can change it  
**[5:33:51]** depending on whether we are liking or  
**[5:33:53]** not and we're going to write if as  
**[5:33:55]** favorited so if we already have this  
**[5:33:57]** listing like that we want to unlike it  
**[5:33:59]** right so we're going to write a request  
**[5:34:01]** is equal to an arrow function which  
**[5:34:04]** we'll call axials.delete  
**[5:34:07]** like this making the right uh my bad  
**[5:34:10]** right template literals like this and  
**[5:34:12]** inside right Splash API slash favorites  
**[5:34:15]** slash and open this special object in  
**[5:34:18]** which we will write a listing ID like  
**[5:34:21]** that great uh and then in this else  
**[5:34:24]** function you're gonna write request  
**[5:34:25]** which is also an arrow function but this  
**[5:34:28]** time it's going to call a post request  
**[5:34:30]** so access that post and again open  
**[5:34:32]** template literals and just write slash  
**[5:34:34]** API slash favorites slash listing ID  
**[5:34:38]** like that great and just below that  
**[5:34:41]** we're gonna write await request  
**[5:34:45]** like that and then you can write router  
**[5:34:47]** Dot refresh  
**[5:34:50]** and post dot success  
**[5:34:54]** which in which you can just write  
**[5:34:55]** success like this  
**[5:34:58]** and in the patch block right here all  
**[5:35:01]** we're gonna do is toast that error  
**[5:35:03]** something went wrong like that and now  
**[5:35:06]** let's fill this uh dependency array  
**[5:35:09]** right here  
**[5:35:11]** so I'm gonna add current user I'm going  
**[5:35:15]** to add has favorited I'm going to add  
**[5:35:18]** listing ID I'm going to add login model  
**[5:35:21]** and I'm going to add the router like  
**[5:35:24]** that beautiful and now we have to export  
**[5:35:27]** these functions at the bottom so just go  
**[5:35:29]** ahead and write return  
**[5:35:31]** as favorited and toggle pair it like  
**[5:35:35]** this and remember to export vehicle uh  
**[5:35:39]** use favorite book like that great and  
**[5:35:44]** now we can go back into components  
**[5:35:48]** heart button right here  
**[5:35:50]** and remember we've hard-coded these  
**[5:35:52]** functions so this time what we're going  
**[5:35:53]** to do is we're going to replace them so  
**[5:35:56]** cons  
**[5:35:57]** as favorited and toggle favorite  
**[5:36:01]** from use favorite  
**[5:36:03]** new hook that we created which you can  
**[5:36:05]** import from dot dot slash hook Slash use  
**[5:36:07]** favorite right here and inside of that  
**[5:36:09]** just open an object and write the  
**[5:36:11]** listing ID and current user just like  
**[5:36:16]** that beautiful and if we set up  
**[5:36:19]** everything correctly we should be able  
**[5:36:21]** to like and unlike something great so  
**[5:36:24]** I'm gonna go and refresh everything and  
**[5:36:26]** I'm gonna open my sidebar right here so  
**[5:36:28]** I can see the network tab  
**[5:36:32]** let's just wait a moment for this to  
**[5:36:34]** load all right uh okay so once this is  
**[5:36:38]** loaded I'm gonna go ahead and try and  
**[5:36:40]** favorite this Europe Sweden Countryside  
**[5:36:42]** listing  
**[5:36:44]** and something went wrong all right uh  
**[5:36:47]** I'm gonna go ahead and see uh what we  
**[5:36:49]** did wrong so the mistake we made is  
**[5:36:52]** actually very simple I want you to go  
**[5:36:54]** back into API favorites listing ID  
**[5:36:57]** route.ds and you can see that I wrote  
**[5:37:00]** export default async post that is not  
**[5:37:03]** correct we just have to export async  
**[5:37:05]** post like that so we export async  
**[5:37:07]** function post and we export as in  
**[5:37:10]** function delete there are no default  
**[5:37:12]** exports in the new route handlers so I'm  
**[5:37:15]** gonna go ahead and refresh and I'm gonna  
**[5:37:18]** try this again to see if this fixed the  
**[5:37:20]** error but I'm pretty sure it did  
**[5:37:23]** suggest in a moment when the page  
**[5:37:25]** compiles I'm gonna go ahead and click  
**[5:37:28]** like  
**[5:37:30]** and as you can see it successfully  
**[5:37:32]** turned red amazing job and I can try and  
**[5:37:35]** click this too I can try unlike this  
**[5:37:38]** great you completely finished uh the  
**[5:37:41]** liking system so just to recap what we  
**[5:37:44]** created I'm gonna close everything so  
**[5:37:48]** inside API we have a new folder called  
**[5:37:51]** favorites and inside of that folder we  
**[5:37:53]** have uh square brackets listing ID and  
**[5:37:57]** inside of there we have route.ds  
**[5:38:00]** inside of there we have export as  
**[5:38:02]** synchronous function post which uses the  
**[5:38:05]** favorite IDs and pushes the new listing  
**[5:38:08]** ID inside of that array and in the same  
**[5:38:11]** way we have our export asynchronous  
**[5:38:13]** function delete which also uses the  
**[5:38:16]** favorite IDs array and filters the  
**[5:38:19]** selected ID out of that array beautiful  
**[5:38:22]** so the bug we had is that I wrote export  
**[5:38:25]** default which actually broke this route  
**[5:38:28]** Handler into not having any Methods at  
**[5:38:31]** all so just make sure when you're  
**[5:38:33]** writing route handlers that you do not  
**[5:38:35]** export default just write export like  
**[5:38:38]** this beautiful great and next thing we  
**[5:38:42]** did is we added this hook use favorite  
**[5:38:45]** right here which if you watched my  
**[5:38:46]** previous tutorials might be something  
**[5:38:48]** you're familiar with already I often use  
**[5:38:51]** this style of hook so this hook accepts  
**[5:38:53]** listing ID and current user it checks  
**[5:38:56]** the current user favorite like this and  
**[5:38:58]** checks whether the listing ID is inside  
**[5:39:01]** of there to know whether to display a  
**[5:39:03]** hard button or an empty gray button and  
**[5:39:07]** we also have a toggle favorite function  
**[5:39:09]** which calls the either delete or post  
**[5:39:12]** request depending on if we have already  
**[5:39:14]** liked this item or not and then uses a  
**[5:39:16]** router that refresh to update everything  
**[5:39:19]** that is on the screen so that's why we  
**[5:39:21]** are seeing this change after an API call  
**[5:39:24]** amazing amazing job  
**[5:39:28]** so before we move on I want to bring  
**[5:39:31]** your attention to our terminal if you  
**[5:39:33]** look closely you will see that we get a  
**[5:39:36]** familiar warning here which says that  
**[5:39:38]** only plain objects can be passed to  
**[5:39:40]** client components from server components  
**[5:39:42]** date objects are not supported the date  
**[5:39:45]** object which we are talking about here  
**[5:39:47]** is our created add field so let's take a  
**[5:39:51]** look where this is happening if you go  
**[5:39:54]** into your app folder and into your page  
**[5:39:57]** right here you can see that we use  
**[5:39:59]** listings await get listings here so this  
**[5:40:02]** is a server component and we are passing  
**[5:40:05]** data to a listing card which if you open  
**[5:40:08]** it and look at the top  
**[5:40:10]** is a client component so this is where  
**[5:40:13]** that warning is happening so what we  
**[5:40:16]** have to do is we have to go back into  
**[5:40:18]** our get listings action so go into app  
**[5:40:21]** actions right here get listings and  
**[5:40:24]** instead of just returning listings like  
**[5:40:26]** this I'm gonna return safe listings so  
**[5:40:28]** what I'm going to write is const saved  
**[5:40:30]** listings and I'm gonna iterate over the  
**[5:40:34]** existing listing so I'm going to write  
**[5:40:35]** listings.map  
**[5:40:37]** and I'm gonna extract this one listing  
**[5:40:40]** and I'm going to open a function and I'm  
**[5:40:43]** going to return an immediate object here  
**[5:40:44]** so I can spread the current listing like  
**[5:40:47]** this and all I'm gonna do is I'm going  
**[5:40:49]** to fix the created ad like this and I'm  
**[5:40:52]** gonna turn it into listing dot created  
**[5:40:56]** at dot to ISO string like that so it's  
**[5:41:00]** not a date that we are passing to the  
**[5:41:03]** client component and then I'm gonna  
**[5:41:05]** write return  
**[5:41:06]** save listings like this and in order to  
**[5:41:10]** do that I also have to create a new type  
**[5:41:13]** so let's go back into our app folder  
**[5:41:15]** into types into index.ts and just above  
**[5:41:19]** safe user let's write export type save  
**[5:41:23]** listing and we're going to write omit  
**[5:41:26]** and we're going to open uh this pointy  
**[5:41:29]** brackets again in the first parameter  
**[5:41:31]** I'm gonna write  
**[5:41:33]** um listing and in the second one I'm  
**[5:41:35]** gonna write created at like this and you  
**[5:41:39]** can import this listing from at Prisma  
**[5:41:42]** slash client right here at the top where  
**[5:41:44]** we have our user so in our omit method  
**[5:41:47]** right here we're gonna omit from listing  
**[5:41:50]** and we're going to take the field  
**[5:41:51]** created at and now we have to add an add  
**[5:41:54]** sign like here open an object inside and  
**[5:41:57]** we're going to replace this created app  
**[5:41:59]** with a string just like that and now we  
**[5:42:03]** can use this save listing so let's go  
**[5:42:06]** into our our app let's go into  
**[5:42:09]** page.psx and we no longer have to put  
**[5:42:13]** any here  
**[5:42:14]** because it's typed right here as you can  
**[5:42:17]** see and now in this listing card  
**[5:42:20]** you can go into a app into components  
**[5:42:24]** listings listing card right here and  
**[5:42:27]** instead of data being listing it's going  
**[5:42:29]** to be safe listing which you can input  
**[5:42:31]** from apps types where we already  
**[5:42:34]** imported our safety user like that and  
**[5:42:37]** now if you go back into page.dsx you can  
**[5:42:40]** see there is no error happening because  
**[5:42:42]** the data that we expect and the data  
**[5:42:44]** that we are passing is matching great  
**[5:42:47]** job and if you go ahead and look into  
**[5:42:49]** our terminal you can see that even when  
**[5:42:51]** we refresh there are no uh warnings  
**[5:42:55]** happening so just wait a second for this  
**[5:42:57]** to compile  
**[5:42:59]** and you can see that those warnings  
**[5:43:00]** mentioning that only plain objects can  
**[5:43:03]** be sent to client components are  
**[5:43:05]** completely gone because we sanitized our  
**[5:43:08]** listing to pass a string in place of  
**[5:43:11]** created ad which was previously a date  
**[5:43:15]** object  
**[5:43:17]** great so we have refreshed and there are  
**[5:43:20]** no warnings in our console great and now  
**[5:43:23]** we're gonna move on and we're gonna  
**[5:43:24]** create an individual page for each of  
**[5:43:27]** these listings  
**[5:43:29]** so let's start by closing everything up  
**[5:43:33]** and let's go into our app folder right  
**[5:43:36]** here and we're going to create a new  
**[5:43:38]** folder here called listings  
**[5:43:41]** like that and inside of that folder  
**[5:43:44]** we're going to create another folder  
**[5:43:45]** open square brackets and write listing  
**[5:43:48]** ID like that and inside of that folder  
**[5:43:51]** you're going to create a  
**[5:43:53]** page.tsx just like that and I'm gonna  
**[5:43:57]** name it listing page like this and all  
**[5:44:00]** I'm going to return for now is a div  
**[5:44:03]** which is going to say uh my individual  
**[5:44:06]** listing page like that and if you save  
**[5:44:10]** and if you try and click on any of those  
**[5:44:12]** you should no longer get a 404 error you  
**[5:44:16]** should now see this my individual  
**[5:44:18]** listing page with the URL Slash listings  
**[5:44:20]** slash our listing ID if for any reason  
**[5:44:24]** you're not getting that and you're  
**[5:44:26]** getting a 404 just confirm that the URL  
**[5:44:28]** is Slash listings and slash an ID and  
**[5:44:32]** you can check that if you go into  
**[5:44:33]** components listings listing card right  
**[5:44:36]** here you can see that on the main div we  
**[5:44:40]** redirect the Slash listings slash data  
**[5:44:43]** ID so make sure there is no API in front  
**[5:44:45]** of this because this is all client  
**[5:44:46]** routing here great so I'm going to go  
**[5:44:49]** back into uh I'm gonna collapse this  
**[5:44:51]** into app listings folder listing ID  
**[5:44:54]** folder page.psx right here and in order  
**[5:44:58]** to load this individual listing using  
**[5:45:00]** the ID that we have in the parameters uh  
**[5:45:03]** we're gonna we're gonna have to create  
**[5:45:05]** an action so let's go into our actions  
**[5:45:09]** right here and create a new file called  
**[5:45:11]** get listing by id.ds so again this is  
**[5:45:15]** not a route this is a direct  
**[5:45:17]** communication from server component to  
**[5:45:19]** the database which again I think is  
**[5:45:21]** really really cool so let's start by  
**[5:45:23]** importing our Prisma so input Prisma  
**[5:45:26]** from add slash app slash lib slash  
**[5:45:29]** Prisma really like that let's write an  
**[5:45:32]** interface I parents  
**[5:45:34]** so it is going to accept a listing ID  
**[5:45:37]** which is a type of string like that and  
**[5:45:39]** let's export default  
**[5:45:41]** asynchronous function  
**[5:45:45]** get listing by ID like that and the  
**[5:45:49]** parameters is going to be params I turns  
**[5:45:52]** just like that you can open an object  
**[5:45:55]** here and write a try and catch block so  
**[5:45:58]** in this try block first I'm gonna  
**[5:46:00]** extract the listing ID from the parents  
**[5:46:02]** so listing ID irons like that then I'm  
**[5:46:06]** gonna check uh actually I'm not gonna  
**[5:46:08]** check anything I can use this listing ID  
**[5:46:10]** directly because this is not uh an API  
**[5:46:13]** route so let's go ahead and write const  
**[5:46:14]** listening is equal to await  
**[5:46:17]** prisma.listing that find unique  
**[5:46:21]** where ID is listing ID like this  
**[5:46:26]** and we're gonna add includes sorry  
**[5:46:29]** include like this user true so we want  
**[5:46:32]** to load the user so we can load the  
**[5:46:34]** profile image and the name of the user  
**[5:46:37]** who owns this listing great now we're  
**[5:46:40]** just going to check if there isn't the  
**[5:46:42]** listing by chance so if there is no  
**[5:46:43]** listing we're just going to return null  
**[5:46:46]** like this great and now technically what  
**[5:46:49]** we could do is just return listing but  
**[5:46:52]** you already know that we're gonna get  
**[5:46:54]** some errors sorry not errors we're going  
**[5:46:55]** to get warnings in our terminal because  
**[5:46:57]** we are sending date objects so let's go  
**[5:47:00]** ahead and sanitize this uh right here in  
**[5:47:03]** this action so instead of returning  
**[5:47:06]** listing we're going to spread listing in  
**[5:47:08]** this object and first let's solve the  
**[5:47:10]** created add field so we're gonna replace  
**[5:47:12]** that with listing.created at that  
**[5:47:16]** ISO string like that great and we're  
**[5:47:20]** gonna add a comma and now we have to  
**[5:47:21]** sanitize our user from the listing so go  
**[5:47:24]** ahead and open the user object and  
**[5:47:26]** spread listing that user inside and now  
**[5:47:30]** we just have to fix the created ad field  
**[5:47:32]** again so go ahead and write listing  
**[5:47:35]** dot user dot created add that to ISO  
**[5:47:39]** string like that below that let's fix  
**[5:47:41]** the updated ad so  
**[5:47:45]** listing.user.updated at to ISO string  
**[5:47:49]** like that and adjust at the end we have  
**[5:47:52]** to fix the email verified which is going  
**[5:47:56]** to be  
**[5:47:57]** listing.user dot email verified  
**[5:48:01]** question mark because it might be null  
**[5:48:04]** so make sure you put question mark dot  
**[5:48:06]** to ISO string like that pipeline now so  
**[5:48:10]** we fixed any type errors great so we can  
**[5:48:14]** return that safely and let's just finish  
**[5:48:15]** writing our catch block right here so we  
**[5:48:18]** can attach an error which is a type of  
**[5:48:20]** any and we're going to throw new error  
**[5:48:24]** error just like that and we finished our  
**[5:48:28]** action here great and now we can go back  
**[5:48:30]** into app listings listing ID  
**[5:48:33]** page.tsx right here and let's import  
**[5:48:36]** that function here so I'm going to write  
**[5:48:38]** cons listing is equal to await  
**[5:48:42]** get listing by ID and we're going to get  
**[5:48:46]** the parameters uh from our function  
**[5:48:48]** right here so first things first let's  
**[5:48:50]** make this asynchronous like this and  
**[5:48:53]** inside of here let's just extract  
**[5:48:55]** parents and let's give it a type  
**[5:48:58]** of parents I parents which we will  
**[5:49:00]** create right now so go ahead and write  
**[5:49:03]** interface  
**[5:49:04]** I parents  
**[5:49:06]** which is going to have a listing ID  
**[5:49:08]** which is an optional string so you might  
**[5:49:10]** be a bit confused now uh why are we not  
**[5:49:14]** using react uh sorry why are we not  
**[5:49:16]** using next navigation use router here  
**[5:49:19]** since this is in our URL right well  
**[5:49:22]** don't forget this is a server component  
**[5:49:25]** we cannot use hooks inside of here so we  
**[5:49:28]** can only use actions like this which  
**[5:49:30]** directly communicate with the database  
**[5:49:33]** but thankfully we can still access the  
**[5:49:36]** parameters in server components which in  
**[5:49:38]** our case uh is the URL here so I can now  
**[5:49:41]** pass  
**[5:49:43]** um  
**[5:49:43]** listing ID inside so I'm just going to  
**[5:49:45]** write listing ID  
**[5:49:48]** sorry you don't have to do it like this  
**[5:49:50]** you can just pass parents like this  
**[5:49:52]** great and what you can actually do is  
**[5:49:55]** replace this with listing.title for  
**[5:49:58]** example  
**[5:49:59]** of course if listing is available  
**[5:50:02]** but you can see that it is so it says  
**[5:50:04]** Villa in Croatia which is the listing ID  
**[5:50:07]** which I clicked right here great uh and  
**[5:50:10]** now uh since we have this little error  
**[5:50:13]** here saying that listing might be uh  
**[5:50:15]** possibly null because of course if you  
**[5:50:17]** look at the function there is a chance  
**[5:50:19]** that there is no listing and we return  
**[5:50:20]** null uh let's fix that by uh importing  
**[5:50:24]** empty State here so I'm going to go  
**[5:50:26]** ahead and write if there is no listing  
**[5:50:28]** we're going to return and go ahead and  
**[5:50:31]** wrap this in client  
**[5:50:33]** only like this you can import client  
**[5:50:35]** only from add slash app slash components  
**[5:50:38]** slash client only and inside of this  
**[5:50:40]** we're gonna write empty state which you  
**[5:50:43]** can import from add slash app slash  
**[5:50:45]** component slash empty State like that  
**[5:50:48]** beautiful uh and now we're gonna write  
**[5:50:51]** the actual uh client component for our  
**[5:50:54]** individual listing so we're going to  
**[5:50:56]** replace this div with client only as  
**[5:50:59]** well in this main return function and  
**[5:51:02]** instead of using uh this title we're  
**[5:51:05]** gonna write listing to client like this  
**[5:51:08]** which we are going to create in a moment  
**[5:51:11]** and we're going to pass a listing  
**[5:51:13]** like this and we're also going to pass  
**[5:51:16]** the current user  
**[5:51:18]** like this which means we also have to  
**[5:51:21]** add our current user so let's go ahead  
**[5:51:22]** and write const current user await get  
**[5:51:26]** current user which you can import from  
**[5:51:29]** add slash app actions get current user  
**[5:51:32]** right here at the top great and of  
**[5:51:35]** course if we save we're gonna get an  
**[5:51:37]** error because listing client does not  
**[5:51:40]** exist  
**[5:51:42]** so let's go ahead and let's create a  
**[5:51:45]** listing client component remember we no  
**[5:51:48]** longer have to write our components  
**[5:51:49]** inside components so what I'm going to  
**[5:51:51]** do to make this simpler is I'm going to  
**[5:51:54]** create that inside of this listing ID  
**[5:51:56]** folder on the same level where our  
**[5:51:59]** page.dsx lies on so I'm going to create  
**[5:52:02]** click uh new new file here in this  
**[5:52:04]** listing ND folder and we're going to  
**[5:52:06]** name it listing  
**[5:52:08]** client.psx just like that and I'm gonna  
**[5:52:11]** write uh listing the client like this  
**[5:52:15]** and we're just going to return an empty  
**[5:52:17]** uh div inside we're just gonna say a  
**[5:52:20]** listing client like that and let's go  
**[5:52:23]** back into page.dsx here and let's import  
**[5:52:26]** listing client from dot slash listing  
**[5:52:29]** client because they are in the same  
**[5:52:31]** folder after all and you can now click  
**[5:52:34]** refresh and the error should go away  
**[5:52:37]** great  
**[5:52:39]** let's just wait a second that this  
**[5:52:41]** compiles  
**[5:52:42]** great and we see the listing client  
**[5:52:45]** option right here  
**[5:52:47]** so let's go back into our listing client  
**[5:52:50]** component right here and let's write an  
**[5:52:53]** interface so interface listing client  
**[5:52:58]** props first we're gonna accept  
**[5:53:00]** reservations which are optional and  
**[5:53:02]** they're a type of reservation which you  
**[5:53:04]** can import from at Prisma slash client  
**[5:53:07]** and just add an array at the end because  
**[5:53:09]** there will be an array of reservations  
**[5:53:11]** right now we are not passing them and we  
**[5:53:13]** will work with them a bit later in this  
**[5:53:15]** tutorial all right after that we're  
**[5:53:18]** going to pass our listing which is  
**[5:53:20]** required and it is a type of safe  
**[5:53:22]** listing which you can import from ad app  
**[5:53:25]** slash types and we created this at the  
**[5:53:27]** beginning of this tutorial so I mean  
**[5:53:29]** this section of creating a listing a  
**[5:53:32]** client and one thing about this safe  
**[5:53:35]** listing so it's not entirely correct to  
**[5:53:37]** be just safe listing because if you go  
**[5:53:39]** and look into our actions get listing by  
**[5:53:41]** ID we also include the user so the type  
**[5:53:44]** is now different it's not just a safe  
**[5:53:46]** listing so so go back into your listing  
**[5:53:49]** your client and make sure you write safe  
**[5:53:51]** listing and  
**[5:53:53]** open an object and write user say user  
**[5:53:57]** as well from add app slash types great  
**[5:54:00]** and we also have the current user which  
**[5:54:02]** is optional and it's a type of save user  
**[5:54:05]** type null like this and let's just  
**[5:54:08]** assign these props here so react.fc  
**[5:54:11]** listing client uh my bad so listing  
**[5:54:15]** client props like that  
**[5:54:17]** and let's extract these values so for  
**[5:54:19]** now all I'm going to extract is listing  
**[5:54:21]** and current user like that beautiful and  
**[5:54:25]** if you go into page.tsx you can see that  
**[5:54:27]** our errors have gone away because our  
**[5:54:29]** listing is matching our values great all  
**[5:54:33]** right so now let's extract the category  
**[5:54:36]** from our listing if you look into our  
**[5:54:39]** database in the listing you can see that  
**[5:54:41]** we do have a category stored and it's a  
**[5:54:43]** string called beach in this case but our  
**[5:54:47]** category object actually has an icon and  
**[5:54:49]** some description so we're going to  
**[5:54:51]** create a constant which will use the  
**[5:54:53]** existing categories array from  
**[5:54:55]** categories component to get that exact  
**[5:54:58]** category so let's go ahead and write  
**[5:55:00]** const category use memo  
**[5:55:04]** don't forget the dependency array right  
**[5:55:06]** here and what we're going to do is  
**[5:55:08]** return categories  
**[5:55:10]** which you can import from add slash app  
**[5:55:13]** slash components slash now bar slash  
**[5:55:15]** categories again I'm going to repeat  
**[5:55:16]** this we already did this once but just  
**[5:55:19]** in case uh you forgot so you can import  
**[5:55:22]** and destructure lowercase categories  
**[5:55:25]** from a component called categories in  
**[5:55:28]** our navbar right here and you forgot if  
**[5:55:30]** you forgot that that is well that is  
**[5:55:32]** this array of categories so we are going  
**[5:55:34]** to map over all of these categories and  
**[5:55:37]** we're going to match the label so we can  
**[5:55:39]** get the icon and the description all  
**[5:55:42]** right let's go back into the listing  
**[5:55:44]** client here and now that you have  
**[5:55:45]** imported these categories here what  
**[5:55:47]** we're going to do is use dot find inside  
**[5:55:50]** and we're going to find this uh item  
**[5:55:53]** like that  
**[5:55:55]** and what we're going to do is  
**[5:55:58]** item.label is equal to listing.category  
**[5:56:01]** like that and in the dependency array  
**[5:56:04]** don't forget to add  
**[5:56:06]** um listing like that great actually you  
**[5:56:10]** don't have to pass the whole listing you  
**[5:56:12]** can just pass listing dot category  
**[5:56:13]** because it is a string great and now  
**[5:56:17]** let's go and let's actually style our  
**[5:56:20]** content here so instead of this div it's  
**[5:56:23]** going to start with a container which  
**[5:56:25]** you can import from add slash app slash  
**[5:56:27]** components slash container which I did  
**[5:56:29]** right here all right uh inside of that  
**[5:56:32]** I'm going to create a div and I'm going  
**[5:56:34]** to the class name  
**[5:56:36]** of Max W screen LG and mx-auto like that  
**[5:56:43]** right and inside of that I'm gonna  
**[5:56:46]** create another div and give it a class  
**[5:56:48]** name of flex Flex hole Gap dash six  
**[5:56:52]** great and now inside of here I'm gonna  
**[5:56:56]** create a new component called listing  
**[5:56:58]** head like this  
**[5:57:00]** and I'm gonna pass a couple of props so  
**[5:57:03]** I'm gonna give it a title of listing dot  
**[5:57:05]** title  
**[5:57:07]** like that I'm gonna give it an image a  
**[5:57:10]** source of listing.image source I'm gonna  
**[5:57:14]** pass location value which is listing dot  
**[5:57:16]** location value I'm gonna pass an ID  
**[5:57:19]** which is listing.id and I'm gonna pass  
**[5:57:22]** current user which we can get from  
**[5:57:24]** current user because that is one of the  
**[5:57:26]** props in this listing client component  
**[5:57:28]** right here and if you save of course as  
**[5:57:31]** always we get an error because this  
**[5:57:32]** component does not exist so we're gonna  
**[5:57:36]** have to create that one so let's go  
**[5:57:39]** ahead and let's go into our  
**[5:57:42]** components listings and create a new  
**[5:57:45]** file called listinghead.dsx  
**[5:57:50]** great  
**[5:57:51]** and I'm just going to go ahead and fix  
**[5:57:53]** the error so I'm going to name it  
**[5:57:54]** listing head  
**[5:57:56]** and I'm just going to write an empty  
**[5:57:58]** there saying listing pad like this and  
**[5:58:02]** I'm going to go back into listings  
**[5:58:04]** listing ID file right here listing  
**[5:58:06]** client and I'm going to import listing  
**[5:58:08]** head from add slash app components  
**[5:58:10]** listing listing head right here and once  
**[5:58:13]** I save the errors should go away and oh  
**[5:58:16]** yeah we have another error something  
**[5:58:18]** that I forgot to do here so we're  
**[5:58:20]** getting an error because we're using  
**[5:58:21]** this use memo hook right here and  
**[5:58:23]** because we're trying to import something  
**[5:58:25]** from a client component so it's very  
**[5:58:27]** important that we mark this listing  
**[5:58:29]** client right here so this component  
**[5:58:32]** right here make sure you're inside of  
**[5:58:33]** that and make sure you put  
**[5:58:36]** use client at the top because this is a  
**[5:58:39]** client component you can see how it  
**[5:58:41]** alerts us that uh it's acting like a  
**[5:58:43]** server component and we cannot dot into  
**[5:58:46]** a client module from the server  
**[5:58:48]** component great  
**[5:58:49]** so just refresh so the error goes away  
**[5:58:52]** and we can see our listing ahead which  
**[5:58:56]** should just display listing head text  
**[5:58:58]** inside and just like that we can see the  
**[5:59:02]** listing head great now I'm going to go  
**[5:59:04]** back into my components listings listing  
**[5:59:08]** head right here and first thing let's  
**[5:59:09]** write an interface here but before I do  
**[5:59:12]** that make sure you mark this as you use  
**[5:59:14]** client as well all right so interface  
**[5:59:17]** listing had props we're gonna accept a  
**[5:59:21]** title which is a string  
**[5:59:23]** we're going to accept location value  
**[5:59:25]** which is a string as well image source  
**[5:59:29]** which is a string IB which is a string  
**[5:59:32]** and current user which is optional type  
**[5:59:35]** of save user which you can import from  
**[5:59:37]** add slash app slash types and just swipe  
**[5:59:39]** now right here great and now I'm gonna  
**[5:59:43]** assign these props here so react.fc this  
**[5:59:46]** thing had props  
**[5:59:49]** and I'm gonna extract all of those  
**[5:59:52]** values so title location value image  
**[5:59:55]** source ID and current user just like  
**[5:59:59]** that great and now let's go ahead and  
**[6:00:02]** let's get our full location using this  
**[6:00:05]** location value and we can do that using  
**[6:00:07]** the use countries hook so go ahead and  
**[6:00:10]** write const get by value  
**[6:00:13]** wrong used countries which can import  
**[6:00:16]** from ad slash app slash hooks use  
**[6:00:19]** countries right here great and now just  
**[6:00:22]** fight on location is equal get by value  
**[6:00:27]** location value like that great  
**[6:00:31]** and now instead of this div right here  
**[6:00:34]** write a fragment and the first value  
**[6:00:37]** we're going to write here is going to be  
**[6:00:38]** our heading which can import uh from Doc  
**[6:00:41]** dot slash heading because we are in the  
**[6:00:43]** components folder great so I'm going to  
**[6:00:46]** close this right here I'm going to give  
**[6:00:48]** this a title of title  
**[6:00:50]** I'm going to give this a subtitle uh  
**[6:00:54]** of a template little strings so write  
**[6:00:57]** this  
**[6:00:59]** in an object and you can just write  
**[6:01:01]** location question mark dot region like  
**[6:01:05]** that and give it a comma  
**[6:01:08]** location question mark dot label like  
**[6:01:11]** that and I'm Gonna Save the file and see  
**[6:01:13]** if we did this correctly and we did so  
**[6:01:15]** it's translated to Villa in Croatia and  
**[6:01:18]** my location region and my location label  
**[6:01:21]** great and now just below this heading  
**[6:01:24]** create another div right here  
**[6:01:27]** uh and let's just give it a class name  
**[6:01:29]** of the following classes so we're going  
**[6:01:32]** to add W Dash ooh we're going to add H  
**[6:01:35]** square brackets 60 VH overflow Dash  
**[6:01:40]** hidden rounded XL and relative like that  
**[6:01:44]** and inside of this clip we're actually  
**[6:01:47]** going to load our image so for that  
**[6:01:50]** we're going to use image which you can  
**[6:01:52]** import from uh next slash image I'm  
**[6:01:55]** gonna add that to the top right here all  
**[6:01:57]** right and now that we have that let's  
**[6:02:00]** actually give it an out of image let's  
**[6:02:03]** give it a source of image source let's  
**[6:02:06]** give it a prop fill let's give the class  
**[6:02:09]** name of object dash cover W Dash full  
**[6:02:14]** and ALT of oh we already added an old  
**[6:02:17]** all right and let's save that and see  
**[6:02:19]** what we get and great we have a  
**[6:02:22]** beautiful picture right here and uh just  
**[6:02:25]** below that we're gonna open another div  
**[6:02:28]** right here and we're going to give it a  
**[6:02:30]** class name of absolute top Dash 5 and  
**[6:02:35]** write-5 and inside of that we're gonna  
**[6:02:38]** create another we're going to create  
**[6:02:40]** anything we are going to reuse our hard  
**[6:02:42]** button component which you can import  
**[6:02:44]** from dot dot slash hard button we  
**[6:02:46]** created this already before for our  
**[6:02:48]** listing card component and thankfully we  
**[6:02:51]** can reuse it here again so all we have  
**[6:02:53]** to pass is the listing ID which we have  
**[6:02:56]** passed as ID prop in this component and  
**[6:02:59]** current user  
**[6:03:01]** which we have as current user already  
**[6:03:04]** great so I'm gonna save this now  
**[6:03:07]** and just in a few moments we should see  
**[6:03:09]** the hard button right here and you can  
**[6:03:11]** see that if I go uh to my index page  
**[6:03:14]** right here and if I favorite something  
**[6:03:16]** uh on this page  
**[6:03:19]** so now it's red here and if I click on  
**[6:03:22]** it  
**[6:03:22]** so it loads the individual page you can  
**[6:03:24]** see that my heart is also red here and  
**[6:03:27]** if I try to unlike it from here  
**[6:03:29]** you can see that it becomes grayed out  
**[6:03:31]** and if I go back you can see that it's  
**[6:03:33]** great out here and the same situation is  
**[6:03:35]** for this as well great uh that is it for  
**[6:03:40]** our listing head component right here  
**[6:03:43]** so now we can go back into our listing  
**[6:03:46]** client component right here in listings  
**[6:03:48]** listing ID folder and just below this  
**[6:03:52]** listing ahead let's create another div  
**[6:03:55]** and give it a class name of the  
**[6:03:58]** following classes grid grid Dash calls  
**[6:04:01]** one MD grid Dash calls dash 7 and the  
**[6:04:06]** gap-10 and mt6 like that great and the  
**[6:04:13]** first component we are going to put  
**[6:04:14]** inside here is a new component listing  
**[6:04:18]** info like this and we're gonna pass it a  
**[6:04:21]** couple of props here so first thing is  
**[6:04:23]** going to be user which is listing dot  
**[6:04:26]** user  
**[6:04:27]** category which is category we're gonna  
**[6:04:30]** pass description  
**[6:04:32]** which is which is from  
**[6:04:33]** listing.description  
**[6:04:36]** we're gonna pass in Rune count  
**[6:04:39]** which is listing dot Rune count  
**[6:04:43]** we're gonna pass in guest count which is  
**[6:04:46]** listing  
**[6:04:48]** guest count we're also gonna pass  
**[6:04:51]** bathroom count  
**[6:04:53]** bathroom  
**[6:04:55]** accounts listing dot bathroom counts  
**[6:04:59]** like that all right and we're also going  
**[6:05:02]** to pass location value from listing dot  
**[6:05:05]** location uh value great and after I save  
**[6:05:09]** this of course we're gonna get an error  
**[6:05:12]** so let's just go back into components  
**[6:05:14]** listings and create a new file listing  
**[6:05:17]** info dot PSX great and I'm just gonna  
**[6:05:21]** fix the error so listing info here and  
**[6:05:24]** I'm gonna return as always uh just a div  
**[6:05:27]** virtual play listing info like that and  
**[6:05:31]** you can now safely go back into the  
**[6:05:33]** listings listing ID listing client  
**[6:05:35]** component and just import this from add  
**[6:05:37]** slash app slash components listings  
**[6:05:40]** listing info the same way you did with a  
**[6:05:43]** listing head all right  
**[6:05:46]** and let's just refresh this so the error  
**[6:05:49]** gets away  
**[6:05:51]** great and we have our text listing info  
**[6:05:55]** right here so the component is working  
**[6:05:56]** and now you can go back into components  
**[6:05:59]** listings listing info right here and  
**[6:06:01]** first as always let's write an interface  
**[6:06:05]** but before we do that let's make sure to  
**[6:06:07]** mark it as used Reliant nice okay and  
**[6:06:11]** now let's write the interface so  
**[6:06:12]** interface listing info props  
**[6:06:16]** it's going to have user which is say  
**[6:06:18]** user from add app slash types  
**[6:06:22]** description which is a string it's going  
**[6:06:25]** to have guest count which is a number  
**[6:06:28]** it's gonna have room count it is a  
**[6:06:31]** number as well  
**[6:06:33]** and the same as bathroom count which is  
**[6:06:36]** also a number it's going to have a  
**[6:06:38]** category which is an object which is  
**[6:06:40]** going to have an icon of Icon type  
**[6:06:43]** which you can import from react Dash  
**[6:06:45]** icons like I did right here  
**[6:06:48]** it's also going to have a label which is  
**[6:06:52]** a string  
**[6:06:53]** it's also going to have description  
**[6:06:57]** which is a string as well and I'm just  
**[6:07:00]** going to add a pipe undefined here at  
**[6:07:03]** the end and after that we're gonna have  
**[6:07:05]** location value which is a string as well  
**[6:07:09]** great and I'm going to use this listing  
**[6:07:11]** info props to assign props to this react  
**[6:07:14]** functional component and I'm going to  
**[6:07:16]** extract all of these parameters right  
**[6:07:19]** here so user description discount room  
**[6:07:23]** count bathroom count category and  
**[6:07:27]** location value like that great and now  
**[6:07:30]** we're gonna have to extract our use  
**[6:07:32]** countries code one more time so go ahead  
**[6:07:34]** and write cons  
**[6:07:36]** get by value from used countries and you  
**[6:07:40]** can import that right here from add apps  
**[6:07:42]** hooks use countries great and now  
**[6:07:45]** usually we get the entire location but  
**[6:07:47]** this time we are only going to need  
**[6:07:48]** coordinates go ahead and write on  
**[6:07:50]** coordinates or equal get by value  
**[6:07:54]** location value question mark dot flat  
**[6:07:58]** LNG like that make sure it's all a  
**[6:08:01]** lowercase here great and now let's go  
**[6:08:04]** and style this div right here so I'm  
**[6:08:07]** gonna give it a last name of all Dash  
**[6:08:11]** span-4 Plex Flex Dash call and gap-8 and  
**[6:08:17]** inside that I'm gonna go and create  
**[6:08:19]** another div and give it a class name of  
**[6:08:22]** flex  
**[6:08:24]** Flex let's Dash whole yeah  
**[6:08:28]** and inside of that we create another div  
**[6:08:32]** with the following class names  
**[6:08:35]** so this is going to be a bit longer it's  
**[6:08:37]** going to have that slash XL front semi  
**[6:08:40]** bold Flex Flex Dash row item slash  
**[6:08:43]** Center and gap-2 great and inside of  
**[6:08:47]** that I'm going to create another div and  
**[6:08:49]** I'm gonna write posted by user question  
**[6:08:52]** mark dot name like that great and adjust  
**[6:08:56]** below that what we're gonna do is we're  
**[6:08:58]** gonna add so we can see how it's written  
**[6:09:00]** hosted by Antonio and what I want to do  
**[6:09:02]** here is I want to add my little Avatar  
**[6:09:04]** here so I'm going to add an avatar  
**[6:09:07]** component right here which you can  
**[6:09:09]** import from a dot dot slash auditor and  
**[6:09:12]** let's just uh make this neat and highly  
**[6:09:15]** great and this Avatar if you remembers  
**[6:09:17]** accepts a source prop so we can write  
**[6:09:20]** Source user question mark dot image like  
**[6:09:24]** that great great job and you can see how  
**[6:09:28]** it used the default placeholder here  
**[6:09:31]** all right so this is just a network  
**[6:09:33]** error if that happens you you can just  
**[6:09:35]** refresh  
**[6:09:37]** all right uh and what we want to do next  
**[6:09:40]** is we want to create another div just  
**[6:09:42]** outside of this div that holds the user  
**[6:09:45]** and the image so create another div  
**[6:09:47]** inside  
**[6:09:49]** and give it a class name of the  
**[6:09:51]** following  
**[6:09:55]** go ahead and write Plex Black slash row  
**[6:09:59]** item slash Center Gap Dash 4 font dash  
**[6:10:03]** light and text neutral Dash 500 like  
**[6:10:07]** that great and inside of that press  
**[6:10:10]** create one div which is just going to  
**[6:10:12]** say yes account guests like this and  
**[6:10:16]** then you can copy and paste this again  
**[6:10:18]** and replace it with room count  
**[6:10:23]** room count and instead of guests of  
**[6:10:25]** course you're gonna say rooms and you  
**[6:10:27]** can see how three guests already appear  
**[6:10:29]** here is now three rooms appear here so  
**[6:10:31]** just copy this div one more time and  
**[6:10:34]** replace the last room count with  
**[6:10:35]** bathroom count and the last label as  
**[6:10:39]** bathrooms just like that great great job  
**[6:10:43]** and now just outside of all of these  
**[6:10:47]** three divs so right here at the end just  
**[6:10:50]** write an HR line like that so now we  
**[6:10:53]** have this HR line here and what we're  
**[6:10:55]** gonna display here is our category so  
**[6:10:58]** for that we're going to use this  
**[6:11:00]** conditional category and end  
**[6:11:03]** and we're going to create a new  
**[6:11:05]** component called listing categories here  
**[6:11:09]** and let's add some props to it so it's  
**[6:11:11]** going to have an icon which is category  
**[6:11:14]** that icon is going to have a label which  
**[6:11:18]** is category dot label  
**[6:11:22]** let's give it a description  
**[6:11:24]** which is category dot description like  
**[6:11:27]** that great and now let's go ahead and  
**[6:11:31]** create this listing category uh  
**[6:11:33]** component right here so it's also going  
**[6:11:35]** to lay here in components listings  
**[6:11:37]** folder so I'm gonna head and write  
**[6:11:39]** listing category.tsx  
**[6:11:42]** let's mark this as use client  
**[6:11:46]** and let's just fix the error so listing  
**[6:11:50]** category  
**[6:11:52]** div as always  
**[6:11:54]** listing category like that and now we  
**[6:11:58]** can go back into listing info right here  
**[6:12:01]** and you can just import listing category  
**[6:12:03]** from dot slash listing category because  
**[6:12:06]** they are in the same folder in  
**[6:12:08]** components listings right here great  
**[6:12:11]** great job you're doing so great uh and  
**[6:12:14]** now we're gonna focus on working in this  
**[6:12:16]** listing category here  
**[6:12:18]** so open this up and first let's create  
**[6:12:22]** an interface for this so I'm going to go  
**[6:12:24]** ahead and write interface listing  
**[6:12:26]** category rocks and it's gonna have an  
**[6:12:29]** icon of Icon type which you can import  
**[6:12:32]** from react icons it's going to have a  
**[6:12:34]** label of a string and it's going to have  
**[6:12:37]** a description of string as well and now  
**[6:12:40]** let's just assign this box right here so  
**[6:12:42]** listing category props and just extract  
**[6:12:46]** all of them here so icon playable and  
**[6:12:48]** description great now let's style the  
**[6:12:52]** first div so last name Plex Flex Dash  
**[6:12:55]** call  
**[6:12:56]** gap-6 like that and let's replace this  
**[6:12:59]** inner text here with another div we're  
**[6:13:02]** just going to hold our icon so give it a  
**[6:13:04]** class name of flex Flex Dash row item  
**[6:13:08]** slash Center and GAP Dash four great so  
**[6:13:12]** inside first element we're going to add  
**[6:13:13]** is an icon and where do we get this icon  
**[6:13:17]** well we don't import it from anywhere we  
**[6:13:19]** actually just remap this icon as a  
**[6:13:22]** capital icon here so we create an alias  
**[6:13:24]** and then we can use this as an icon like  
**[6:13:26]** that and let's give it a size of 40 and  
**[6:13:29]** a class name of text Dash neutral Dash  
**[6:13:33]** 600 like that great and just below this  
**[6:13:37]** icon you can see how a little beach icon  
**[6:13:39]** appeared here and just below that I'm  
**[6:13:41]** gonna write another div and I'm going to  
**[6:13:43]** give it a class name of flex flat slash  
**[6:13:47]** poll and inside of that I'm going to  
**[6:13:50]** create another div with a class name of  
**[6:13:54]** textlash LG phone semi bulb and what we  
**[6:13:58]** are going to render inside is label  
**[6:14:01]** and below that we're going to create  
**[6:14:03]** another div the class name  
**[6:14:06]** x dash neutral  
**[6:14:09]** dash 500. light  
**[6:14:13]** and we're just going to write  
**[6:14:14]** description like this great  
**[6:14:17]** so now we just wait a second for this to  
**[6:14:20]** reload and you can see how nice our  
**[6:14:22]** category is being displayed here great  
**[6:14:25]** and now we can go back into listing info  
**[6:14:29]** so go ahead and go into app components  
**[6:14:31]** listing the info right here and let's  
**[6:14:34]** continue to work so just above just  
**[6:14:37]** below this category conditional go ahead  
**[6:14:40]** and create an HR element so we have  
**[6:14:43]** another divider here  
**[6:14:45]** okay let's just wait for this to render  
**[6:14:47]** great so we have another divider here  
**[6:14:49]** and now let's render our description so  
**[6:14:52]** create a div and let's give it a class  
**[6:14:55]** name of text LG phone dash light  
**[6:15:01]** and Text slash neutral Dash 500 and all  
**[6:15:06]** you need to render inside is description  
**[6:15:09]** like that great  
**[6:15:11]** and now you can see how we have our  
**[6:15:13]** description as well and just below this  
**[6:15:16]** div create another HR element so we need  
**[6:15:20]** another divider and what we will do now  
**[6:15:22]** is we're going to add our map but  
**[6:15:25]** remember we have a special way we have  
**[6:15:27]** to import our map from so just above  
**[6:15:29]** this interface in listing info component  
**[6:15:32]** props uh what I want you to do is write  
**[6:15:34]** const map is equal to Dynamic and you  
**[6:15:37]** can import Dynamic from next slash  
**[6:15:40]** Dynamic right here so we're going to  
**[6:15:42]** create a dynamic import  
**[6:15:45]** and open an arrow function and write  
**[6:15:47]** import dot dot slash map right here and  
**[6:15:51]** just open the third object right here  
**[6:15:54]** and write SSR Falls like that great and  
**[6:15:58]** now you can go all the way uh to the  
**[6:16:00]** bottom here  
**[6:16:01]** and just below this HR divider you can  
**[6:16:04]** add map Center coordinates just like  
**[6:16:08]** that and you can save the file and just  
**[6:16:11]** wait a second for this to refresh  
**[6:16:14]** and there we go it's exactly pinpointed  
**[6:16:16]** in Croatia uh where we actually are and  
**[6:16:20]** now if I triangle somewhere else so I'm  
**[6:16:23]** going to try and select this other  
**[6:16:25]** listing which I created last time  
**[6:16:28]** all right so if I click on this feeding  
**[6:16:30]** right here if I load this individually  
**[6:16:32]** you can see that it loads Sweden and  
**[6:16:35]** it's uh uh we have a Countryside  
**[6:16:38]** category here amazing amazing job so in  
**[6:16:41]** the next part uh we're gonna add some  
**[6:16:43]** loading States here so uh we're gonna  
**[6:16:45]** add both the loading state for all of  
**[6:16:47]** these items and we're gonna add a  
**[6:16:49]** loading state for an individual item and  
**[6:16:51]** we're gonna add a reservation date range  
**[6:16:54]** calendar right here on this side  
**[6:16:57]** let's continue by creating the right  
**[6:17:00]** side of this individual listing view  
**[6:17:02]** where we are going to display a calendar  
**[6:17:04]** where users will be able to select a  
**[6:17:07]** date range and Reserve this listing so  
**[6:17:10]** I'm going to go ahead and I'm gonna  
**[6:17:11]** collapse everything here and I'm gonna  
**[6:17:14]** go into app listings listing ID and I'm  
**[6:17:17]** going to select listing client component  
**[6:17:19]** right here and I'm going to go all the  
**[6:17:21]** way to the top here and just above this  
**[6:17:23]** interface I'm going to create a constant  
**[6:17:26]** uh initial date  
**[6:17:28]** range like that and it's going to be an  
**[6:17:31]** object which is going to have a start  
**[6:17:33]** date of new date like that  
**[6:17:37]** it's gonna have an end date of new date  
**[6:17:40]** as well and it's going to have a key  
**[6:17:43]** which has a value of selection just like  
**[6:17:46]** that great and now what I'm gonna do is  
**[6:17:50]** I'm gonna extract these reservations  
**[6:17:52]** which we have in our types right here so  
**[6:17:55]** I'm going to write reservations and one  
**[6:17:58]** very important thing I'm going to give  
**[6:17:59]** it a default value of an empty array so  
**[6:18:02]** make sure you add reservations equals to  
**[6:18:05]** an empty array right here in the props  
**[6:18:07]** so you can always safely run dot map dot  
**[6:18:09]** find and all kind of iterations without  
**[6:18:12]** getting any errors your rate and just  
**[6:18:15]** above this category here first thing I  
**[6:18:17]** want to do is I want to add a login  
**[6:18:18]** model so go ahead and write const login  
**[6:18:21]** model  
**[6:18:23]** equals use login model which you can  
**[6:18:26]** import from add slash app slash hooks  
**[6:18:28]** use login model like that great  
**[6:18:32]** and make sure to execute this hook and  
**[6:18:35]** then uh below that we're going to add  
**[6:18:36]** the router so go ahead and write const  
**[6:18:39]** the router is equal to use router from  
**[6:18:41]** next slash navigation so just make sure  
**[6:18:44]** that you import it from next slash  
**[6:18:46]** navigation and not the next slash router  
**[6:18:48]** and I'm just going to move it here along  
**[6:18:50]** with the other packages great and now  
**[6:18:53]** I'm going to write a constant disable  
**[6:18:55]** the dates so const disabled dates it's  
**[6:18:59]** going to be a used memo again  
**[6:19:01]** open the function inside and don't  
**[6:19:04]** forget to add the dependency array like  
**[6:19:06]** that and what we're going to do inside  
**[6:19:09]** is we're going to iterate over these  
**[6:19:11]** reservations and see if there are any  
**[6:19:12]** dates we have to disable for this  
**[6:19:14]** listing uh because well there is already  
**[6:19:17]** a booked reservation for that so we're  
**[6:19:19]** going to write that by using let dates  
**[6:19:21]** and I'm going to give it a type of date  
**[6:19:23]** and an array so it's going to be an  
**[6:19:25]** array of dates and by default it's going  
**[6:19:27]** to be an empty array and now we're going  
**[6:19:29]** to go over our reservations so go ahead  
**[6:19:32]** and write reservations that for each  
**[6:19:35]** reservation and let's give it the value  
**[6:19:37]** of any for now  
**[6:19:39]** and inside of that you can write const  
**[6:19:41]** range is equal to each day of interval  
**[6:19:45]** from date Dash F and S like that and I'm  
**[6:19:49]** going to import that to the top here as  
**[6:19:51]** well so make sure you import each day of  
**[6:19:53]** interval from date Dash FNS like that  
**[6:19:57]** and inside of that I'm going to open an  
**[6:20:01]** object in this function to give it some  
**[6:20:03]** options uh and what I'm going to write  
**[6:20:05]** is start to be new date reservation dot  
**[6:20:10]** start date like that and below that I'm  
**[6:20:13]** going to write n to be new date  
**[6:20:15]** reservation dot end date like that so  
**[6:20:19]** make sure you have start date here and  
**[6:20:21]** end date here uh great and now we have  
**[6:20:24]** this range right here and all I'm gonna  
**[6:20:27]** write these dates is equal to spreading  
**[6:20:31]** the current dates and just spread the  
**[6:20:33]** range like that great so what we're  
**[6:20:36]** going to do is we're going to iterate  
**[6:20:37]** over all of these reservations and we're  
**[6:20:40]** going to create a range of dates uh  
**[6:20:43]** between start and end date and we're  
**[6:20:45]** gonna pass them to already existing  
**[6:20:47]** dates array right here great and once we  
**[6:20:50]** do that all I'm going to do is return  
**[6:20:52]** dates like that  
**[6:20:55]** all right and now let's just fill this  
**[6:20:58]** dependency array here so we are missing  
**[6:21:00]** reservations so let's go ahead and write  
**[6:21:02]** reservations inside all right uh and I  
**[6:21:06]** just want to replace this reservation we  
**[6:21:08]** didn't have to use any here  
**[6:21:10]** great so we can actually use the  
**[6:21:12]** reservation type so then you will get an  
**[6:21:13]** error if they start date or end date is  
**[6:21:16]** incorrect so you should also get  
**[6:21:18]** autocomplete start date and autocomplete  
**[6:21:20]** dot end date like that perfect all right  
**[6:21:23]** and just uh here what I'm gonna write uh  
**[6:21:26]** I'm gonna add some states I'm going to  
**[6:21:28]** add a function to create the actual  
**[6:21:31]** reservation so first let's create some  
**[6:21:33]** states const is loading and set is  
**[6:21:35]** loading it's going to be equal to use  
**[6:21:37]** state  
**[6:21:39]** which you can import from react and the  
**[6:21:41]** default is going to be pulse below that  
**[6:21:44]** we're going to add the total price and  
**[6:21:46]** set total price like this and use state  
**[6:21:49]** by default it's going to be listing dot  
**[6:21:51]** price  
**[6:21:52]** and last one is going to be day three  
**[6:21:54]** inch so I'm going to write date range  
**[6:21:55]** and set blade range  
**[6:21:58]** use State and default is going to be  
**[6:22:01]** initial date range like that and I'm  
**[6:22:05]** just going to give this a value of range  
**[6:22:07]** and you can you'll be able to import  
**[6:22:10]** that later so for now actually don't  
**[6:22:12]** write anything here  
**[6:22:14]** you can just write this  
**[6:22:16]** all right uh and just below that uh I'm  
**[6:22:20]** gonna write a function to create our  
**[6:22:22]** reservation  
**[6:22:24]** so go ahead and write const on create  
**[6:22:27]** reservation is equal to use callback  
**[6:22:29]** which you can import from react  
**[6:22:31]** open a function and don't forget the  
**[6:22:34]** dependency array and first things first  
**[6:22:36]** uh if there is no current user we're  
**[6:22:39]** gonna return login model on open so if  
**[6:22:42]** we try and make a reservation and if we  
**[6:22:44]** are not logged in we're going to open  
**[6:22:45]** the login model great and then we're  
**[6:22:49]** gonna set is loading to true because the  
**[6:22:52]** process has begun and we're going to  
**[6:22:54]** import axis from axis right here I'm  
**[6:22:57]** going to add it to the top  
**[6:23:00]** and we're going to make a DOT host call  
**[6:23:03]** to slash API slash reservations like  
**[6:23:06]** that  
**[6:23:08]** and we're going to open this and we're  
**[6:23:09]** going to add total price like that we're  
**[6:23:12]** going to add a start date which is date  
**[6:23:15]** range we got start date and we're gonna  
**[6:23:18]** add end date which is date range that  
**[6:23:20]** end date like that and a listing ID  
**[6:23:23]** which is listing question mark dot ID  
**[6:23:26]** like that and before we collapse this  
**[6:23:29]** we're going to add a DOT then function  
**[6:23:31]** right here uh which is going to trigger  
**[6:23:34]** a toast of success so we're going to add  
**[6:23:36]** a post from react code toast so I'm  
**[6:23:38]** going to add that to the top as well  
**[6:23:40]** like this all right and we're going to  
**[6:23:45]** write those dot success  
**[6:23:47]** this thing reserved like that great and  
**[6:23:51]** then we're just gonna write set date  
**[6:23:53]** range to be reset to initial date range  
**[6:23:57]** like that and for now I'm gonna write a  
**[6:23:59]** comment here uh redirect to uh Slash  
**[6:24:03]** trips which doesn't exist yet so for now  
**[6:24:06]** all I'm gonna write is rather that  
**[6:24:08]** re-crash like this great and now let's  
**[6:24:11]** write the cat function  
**[6:24:14]** inside of that we're going to write post  
**[6:24:16]** that error something went wrong  
**[6:24:20]** like that and finally uh all we're gonna  
**[6:24:23]** do is we're gonna write set is loading  
**[6:24:26]** to false perfect uh and now of course we  
**[6:24:29]** have to fill this dependency array so  
**[6:24:32]** let's go ahead and let's write total  
**[6:24:33]** price date range listing question mark  
**[6:24:37]** dot ID we're gonna write the router  
**[6:24:39]** current user whoops current user and  
**[6:24:43]** we're gonna add login model like that  
**[6:24:46]** perfect so later we're gonna redirect to  
**[6:24:49]** trips but for now we're just going to  
**[6:24:50]** refresh the router all right and now  
**[6:24:53]** that we have this we can actually create  
**[6:24:56]** a use effect just below that  
**[6:24:59]** so go ahead and write use effect  
**[6:25:01]** which you can import from react  
**[6:25:06]** and add a dependency array right here  
**[6:25:08]** and what we're going to do is we're  
**[6:25:10]** going to change the total price  
**[6:25:12]** depending on how user selects the dates  
**[6:25:14]** in our uh calendar so I'm gonna write if  
**[6:25:17]** date range dot start date and end  
**[6:25:23]** date range dot end date  
**[6:25:26]** and what I'm going to do is I'm gonna  
**[6:25:27]** count how many days that is so I'm gonna  
**[6:25:29]** write const Day Count equals difference  
**[6:25:33]** in days  
**[6:25:35]** and we're gonna pass in day range dot  
**[6:25:38]** end date and date range that start date  
**[6:25:42]** like that all right and just inside of  
**[6:25:46]** that I'm gonna write uh if they count  
**[6:25:50]** and listing dot price and I'm gonna  
**[6:25:53]** write set total price  
**[6:25:56]** to be they count times  
**[6:26:00]** listing that price else I'm gonna write  
**[6:26:04]** set total price to just be listing dot  
**[6:26:07]** price like that and make sure you import  
**[6:26:09]** this difference in days from date Dash  
**[6:26:12]** FNS right here at the top right so what  
**[6:26:15]** our use effect is actually doing is  
**[6:26:17]** going to notice every time I make a  
**[6:26:19]** change in my calendar and it's going to  
**[6:26:22]** count how many days we have selected and  
**[6:26:24]** it's going to multiply that by the  
**[6:26:26]** listing price per night and if there is  
**[6:26:29]** no day count all you can do is just  
**[6:26:30]** display uh a single night price great  
**[6:26:33]** now let's let's add date range and  
**[6:26:36]** listing Dot price inside of that perfect  
**[6:26:41]** and just before we continue I actually  
**[6:26:43]** want to replace this difference in days  
**[6:26:45]** with a similar function called  
**[6:26:47]** difference in  
**[6:26:49]** in calendar days so instead of  
**[6:26:53]** difference in days make sure you import  
**[6:26:55]** difference in calendar days from date  
**[6:26:57]** FNS so what is the difference well  
**[6:26:59]** difference in days will take account of  
**[6:27:02]** the current time so if there are a  
**[6:27:04]** couple of hours missing from the day it  
**[6:27:07]** will not count that as a whole date and  
**[6:27:09]** it's going to return as the wrong total  
**[6:27:10]** price so I'm just going to replace it  
**[6:27:12]** with difference in calendar days to  
**[6:27:14]** remove the times in that calculation so  
**[6:27:16]** your use effect function should look  
**[6:27:19]** something like this in the end you  
**[6:27:21]** should have a date range start a date  
**[6:27:22]** Dent range end date and you're gonna  
**[6:27:24]** calculate the day count using difference  
**[6:27:26]** in calendar days you're gonna pass in  
**[6:27:28]** the end date pass in the start date and  
**[6:27:30]** then we're going to multiply day count  
**[6:27:32]** by the listing price good rate and now  
**[6:27:36]** we can go all the way here to listing  
**[6:27:38]** info and just below that what I'm going  
**[6:27:41]** to write is another div  
**[6:27:44]** and that div is going to have the  
**[6:27:47]** following class names we're going to  
**[6:27:48]** write class name  
**[6:27:50]** order Dash first  
**[6:27:53]** mb-10 and the order Dash last and MD  
**[6:27:58]** call Dash span three and inside of that  
**[6:28:02]** we're going to write a new component  
**[6:28:03]** listing reservation which does not exist  
**[6:28:07]** yet but we are going to create it and of  
**[6:28:10]** course if you save you're going to get  
**[6:28:11]** an error but I'm going to ignore that  
**[6:28:13]** for now and I'm just going to add all of  
**[6:28:15]** the attributes which we will need so  
**[6:28:17]** price  
**[6:28:18]** is equal to listing dot price  
**[6:28:21]** total price is equal to total price  
**[6:28:25]** on change date  
**[6:28:27]** is going to be a function which accepts  
**[6:28:29]** a value and set date range passes the  
**[6:28:33]** very same value all right then we're  
**[6:28:36]** going to have date range which is paid  
**[6:28:39]** range like that we're gonna add on  
**[6:28:41]** submit  
**[6:28:42]** which is going to call on create  
**[6:28:45]** reservation which we created up there  
**[6:28:47]** and we're gonna have disabled to be is  
**[6:28:51]** loading and we're gonna have disabled  
**[6:28:53]** dates to be disabled  
**[6:28:58]** dates like that right and you can ignore  
**[6:29:01]** this typescript warnings for now we're  
**[6:29:03]** going to fix all of that all right so  
**[6:29:05]** now let's go into our app into  
**[6:29:08]** components into listings and create a  
**[6:29:10]** new file called listing preservation.vsx  
**[6:29:14]** great and inside of that uh uh first  
**[6:29:18]** things first let's just write use client  
**[6:29:20]** Here and Now what I'm going to do is I'm  
**[6:29:23]** going to fix the error so this thing  
**[6:29:25]** reservation and I'm just going to return  
**[6:29:27]** uh an empty div like this I'm gonna go  
**[6:29:32]** back into listings listing ID listing  
**[6:29:34]** client here and I'm just going to import  
**[6:29:36]** a listing reservation from add app slash  
**[6:29:40]** components Slash listings slash listing  
**[6:29:42]** reservation right here and I'm going to  
**[6:29:44]** save the file so the error goes away  
**[6:29:47]** great all right I'm going to go back  
**[6:29:50]** into my listing reservation and first  
**[6:29:52]** things first uh I'm going to create an  
**[6:29:54]** interface here so go ahead and write  
**[6:29:56]** interface this thing consideration props  
**[6:30:00]** and it's going to be all of those things  
**[6:30:01]** we passed in the listing client  
**[6:30:03]** components so go ahead and write price  
**[6:30:05]** which is a type of number  
**[6:30:09]** uh date range which is going to be a  
**[6:30:13]** range you're going to see that in a  
**[6:30:15]** second so it's actually a different type  
**[6:30:17]** of range this is an interface one but  
**[6:30:19]** we're gonna import a different one later  
**[6:30:21]** total price which is a number  
**[6:30:25]** on change date which gives a value of  
**[6:30:28]** range and returns a void  
**[6:30:31]** on submit  
**[6:30:34]** which is just an empty void function  
**[6:30:36]** disabled  
**[6:30:38]** is an optional Boolean  
**[6:30:40]** disabled dates which is an array of  
**[6:30:43]** dates great  
**[6:30:46]** and just before we move on I'm going to  
**[6:30:49]** install a package so we can import this  
**[6:30:51]** range type right here  
**[6:30:53]** so go into your terminal and you can  
**[6:30:55]** shut down the application and just write  
**[6:30:56]** npm install date Dash sorry npm install  
**[6:31:00]** react Dash date Dash range like that  
**[6:31:08]** great and you can now import  
**[6:31:13]** destruct range from react Dash date Dash  
**[6:31:18]** range uh just like that and we are  
**[6:31:21]** missing the types for this so we also  
**[6:31:23]** need another package npm install Dash  
**[6:31:25]** capital d add types slash react Dash  
**[6:31:29]** date Dash range like that so we actually  
**[6:31:32]** get this range type and now if you wait  
**[6:31:35]** a second in your code you can see that  
**[6:31:36]** you have this interface range uh and  
**[6:31:39]** it's exactly what we want here great so  
**[6:31:41]** make sure date range is using this  
**[6:31:43]** interface range which we imported from  
**[6:31:44]** here and this value is the very same  
**[6:31:47]** thing great and you can just go ahead  
**[6:31:49]** and write npm run Dev again and just  
**[6:31:51]** make sure to refresh uh your page great  
**[6:31:54]** and now I'm going to assign all of these  
**[6:31:56]** props to this component right here so  
**[6:31:58]** react.fc like that and I'm gonna  
**[6:32:01]** restructure all of the parameters so I'm  
**[6:32:03]** going to write the price  
**[6:32:04]** date range total price on change date on  
**[6:32:10]** submit  
**[6:32:11]** disabled and disabled dates like that uh  
**[6:32:16]** great and now I'm just gonna wait a  
**[6:32:18]** second for my page to compile so you can  
**[6:32:20]** see the changes that I'm doing great so  
**[6:32:22]** now the page has compiled and I'm going  
**[6:32:24]** to start styling this side of our  
**[6:32:26]** container great so let's give this a  
**[6:32:28]** couple of class names here  
**[6:32:30]** whoops  
**[6:32:32]** like this and we're going to give it a  
**[6:32:34]** BG of white rounded Dash XL border Dash  
**[6:32:39]** square brackets one pixel border Dash  
**[6:32:42]** neutral Dash 200 and overflow Dash  
**[6:32:45]** hidden like that all right uh and now  
**[6:32:49]** you can see a small little line here  
**[6:32:51]** which is going to turn into a box so  
**[6:32:53]** write another div inside and give it a  
**[6:32:56]** class name of Plex Flex Dash roll items  
**[6:33:01]** Dash Center Gap dash one  
**[6:33:03]** mp-4 like that and uh now you can see a  
**[6:33:08]** little bigger box here now inside of  
**[6:33:10]** that create another div right here and  
**[6:33:14]** we're going to say class name  
**[6:33:16]** uh tax Dash to excel font plus semi bold  
**[6:33:19]** and I'm gonna write a dollar sign space  
**[6:33:22]** and just write a price prop right here  
**[6:33:25]** and that will display our nightly price  
**[6:33:28]** so this is a price per night if you  
**[6:33:29]** remember we set a very large price for  
**[6:33:32]** this second listing here great and just  
**[6:33:34]** below that Dave I'm gonna create another  
**[6:33:37]** one  
**[6:33:38]** and I'm going to write class name  
**[6:33:40]** on flashlight  
**[6:33:42]** neutral Dash 600 and inside of that I'm  
**[6:33:46]** just gonna write Knight so we know that  
**[6:33:47]** this is a price uh per one night like  
**[6:33:50]** that uh oh great and now just below uh  
**[6:33:54]** the second div uh I'm gonna write an HR  
**[6:33:56]** tag like that so we get another darker  
**[6:33:59]** line here at the bottom and we're gonna  
**[6:34:01]** create a new component here which is  
**[6:34:03]** going to be called calendar so I'm going  
**[6:34:05]** to write a calendar like this  
**[6:34:08]** and I'm going to give it a prop of value  
**[6:34:10]** which is date range and I'm going to  
**[6:34:13]** give it prop of disabled dates which is  
**[6:34:16]** disabled dates like that and I'm gonna  
**[6:34:19]** write on change  
**[6:34:20]** value  
**[6:34:22]** and on change is going to be on change  
**[6:34:25]** date value dot selection  
**[6:34:28]** like that  
**[6:34:30]** so make sure you have this calendar  
**[6:34:32]** component right here with the value of  
**[6:34:34]** the age range disabled dates disable  
**[6:34:36]** dates and on change which is an arrow  
**[6:34:38]** function which accepts the value and  
**[6:34:40]** calls the on change date prop and gives  
**[6:34:42]** it a value dot selection like that and  
**[6:34:46]** if you save of course we're gonna get an  
**[6:34:48]** error so let's go into components and  
**[6:34:51]** let's go into inputs and create a new  
**[6:34:53]** file  
**[6:34:54]** calendar.psx like that and first things  
**[6:34:57]** first I'm just going to fix the error  
**[6:35:01]** so make sure you name this calendar like  
**[6:35:05]** this great and inside I'm just going to  
**[6:35:07]** return an empty div for now and I'm  
**[6:35:09]** gonna go back into uh listings listing  
**[6:35:13]** reservation right here and I'm going to  
**[6:35:14]** import calendar from dot dot uh Slash  
**[6:35:18]** inputs slash calendar like this and the  
**[6:35:20]** error should go away I'm now going to go  
**[6:35:23]** back into calendar and first things  
**[6:35:25]** first let's mark this as use client here  
**[6:35:28]** at top and let's write an interface so  
**[6:35:32]** my interface it's going to be the uh  
**[6:35:34]** sorry calendar  
**[6:35:36]** props which is going to have a value  
**[6:35:38]** which is a type of range which you can  
**[6:35:40]** import from react Dash date Dash range  
**[6:35:43]** it's going to have an unchanged prop  
**[6:35:45]** which is going to send that value which  
**[6:35:47]** is a type of range T dict which you can  
**[6:35:51]** also import from react Dash date that  
**[6:35:53]** Dash range and it's going to return an  
**[6:35:55]** empty void and we're also going to have  
**[6:35:57]** disabled dates which is a question mark  
**[6:35:59]** So optional and it's an array of dates  
**[6:36:02]** like that great and now inside of that  
**[6:36:05]** I'm gonna assign this props here so I'm  
**[6:36:08]** going to write react.fc calendar props  
**[6:36:11]** like that and I'm going to extract all  
**[6:36:13]** of those values so value on change and  
**[6:36:16]** disable dates like that great and now  
**[6:36:19]** instead of returning uh this div what  
**[6:36:22]** I'm actually going to return is date  
**[6:36:24]** range and you can import date range from  
**[6:36:27]** react Dash date Dash range so make sure  
**[6:36:29]** you don't import date range quicker that  
**[6:36:31]** is another component and let's give this  
**[6:36:34]** uh let's actually save this so perhaps  
**[6:36:37]** we can already see something  
**[6:36:41]** great and you can see that I see this  
**[6:36:44]** very weird calendar here so first thing  
**[6:36:46]** we have to do is we have to import some  
**[6:36:49]** Styles so go ahead and write import  
**[6:36:52]** react.state Dash range slash this slash  
**[6:36:55]** Styles Dash CSS and below that import  
**[6:36:59]** react Dash date Dash range slash disk  
**[6:37:03]** slash team slash default.css like that  
**[6:37:07]** and now if you save and just wait for  
**[6:37:09]** this to compile uh we should see a  
**[6:37:12]** better looking date great great job and  
**[6:37:15]** now let's actually add some props here  
**[6:37:17]** so I'm going to write range colors it's  
**[6:37:20]** going to be an object with an array  
**[6:37:22]** which is going to accept a single color  
**[6:37:25]** which is uh 2 6 2 6 2 6 like that all  
**[6:37:30]** right ranges is going to be an object  
**[6:37:33]** which accepts an array like this a value  
**[6:37:37]** like that date is going to be the  
**[6:37:39]** default date which is new date like that  
**[6:37:42]** uh on change it's gonna call the on  
**[6:37:44]** change prop  
**[6:37:46]** direction is going to be vertical  
**[6:37:49]** and show date display is going to be  
**[6:37:52]** pulse  
**[6:37:54]** minimum date is going to be new dates so  
**[6:37:56]** we don't want to select any of the dates  
**[6:37:58]** in the past and disabled dates is going  
**[6:38:01]** to be the prop disabled uh date like  
**[6:38:04]** that great and if you save this and just  
**[6:38:07]** wait for this to refresh you should see  
**[6:38:09]** a bit of a different uh calendar right  
**[6:38:11]** here and you can see how all of my  
**[6:38:12]** previous days here are disabled and you  
**[6:38:14]** can play around you can go forward you  
**[6:38:15]** can go backwards great and then you can  
**[6:38:17]** see that our date range doesn't exactly  
**[6:38:19]** look uh doesn't fill the entire screen  
**[6:38:21]** so to fix that let's go into a app right  
**[6:38:26]** here let's close everything so go into  
**[6:38:27]** app folder into  
**[6:38:29]** globals.css and I want you to add dot  
**[6:38:32]** RDR month and give it a value of width  
**[6:38:36]** 100 and just add important uh at the end  
**[6:38:40]** right here and also add dot RDR calendar  
**[6:38:43]** wrapper  
**[6:38:45]** a width of 100  
**[6:38:47]** with important as well and font Dash  
**[6:38:51]** size is going to be 16 pixels important  
**[6:38:53]** as well great  
**[6:38:55]** and now if you save you can see that we  
**[6:38:57]** have a completely different date right  
**[6:39:00]** here great great job  
**[6:39:04]** and just make sure you refresh your page  
**[6:39:06]** so you see most up-to-date changes here  
**[6:39:09]** on this calendar and you will actually  
**[6:39:11]** be able to see how we can now select 9  
**[6:39:14]** and 13 16 and 19 but we cannot select uh  
**[6:39:18]** disabled dates uh great great job all  
**[6:39:22]** right  
**[6:39:23]** and now what I want to do is I want to  
**[6:39:25]** go back into listing reservation  
**[6:39:28]** so we're going to go into listings  
**[6:39:31]** listing reservation right here  
**[6:39:35]** and just below this calendar we're going  
**[6:39:37]** to add an HR component and I'm going to  
**[6:39:40]** add a div below that  
**[6:39:44]** like this with class name  
**[6:39:47]** whoops  
**[6:39:49]** with a class name of  
**[6:39:52]** b-4 Plex Flex slash row  
**[6:39:58]** items Dash Center justify Dash between  
**[6:40:02]** Pawn Plus semi bold and tax Dash LG  
**[6:40:05]** great and what I'm going to do inside of  
**[6:40:09]** that is write a div which is going to  
**[6:40:11]** say total and below that another div  
**[6:40:14]** which is just going to add a dollar sign  
**[6:40:16]** and write total price like this  
**[6:40:21]** so now if you refresh uh you will  
**[6:40:24]** actually see how we calculate our  
**[6:40:28]** days now great so you can see how for  
**[6:40:31]** one day the price is thousand for four  
**[6:40:34]** days it's three thousand eleven thousand  
**[6:40:37]** great so it multiplies by the number of  
**[6:40:39]** days we selected great great job uh and  
**[6:40:43]** what I'm gonna do next actually  
**[6:40:45]** is I'm gonna go above uh just let's go  
**[6:40:48]** back to this calendar right here uh and  
**[6:40:50]** just below this HR tag before this total  
**[6:40:53]** price I'm gonna write another div inside  
**[6:40:55]** with a class name  
**[6:40:56]** of p-4 and inside of that I'm going to  
**[6:40:59]** write a button like this which you can  
**[6:41:02]** import from dot slash button  
**[6:41:04]** and let's give it a disabled of disabled  
**[6:41:07]** let's give it a label uh Reserve  
**[6:41:13]** and let's give it a on click  
**[6:41:16]** on submit like that and you can import  
**[6:41:19]** this button from dot dot slash button  
**[6:41:21]** right here great so you can now see we  
**[6:41:25]** have a nice button we can select we get  
**[6:41:27]** the calculated price beautiful beautiful  
**[6:41:30]** job  
**[6:41:31]** and now let's just go back into uh  
**[6:41:35]** listings listing client right here and  
**[6:41:38]** you can see how we have an error here in  
**[6:41:40]** this set date range uh use state so what  
**[6:41:44]** we're gonna write here uh is we're going  
**[6:41:46]** to add a pointy brackets here and add  
**[6:41:48]** the range like that and you can import  
**[6:41:49]** that from react Dash date Dash range  
**[6:41:53]** as I did right here I'm gonna add it all  
**[6:41:56]** the way to the top here great uh and  
**[6:42:00]** let's go ahead and let's actually try  
**[6:42:02]** this so I'm gonna open my network Tab  
**[6:42:05]** and we should get an error of course  
**[6:42:06]** because the API uh which you created  
**[6:42:08]** here which points to slash API slash  
**[6:42:10]** reservations does not exist yet but I  
**[6:42:13]** just want to see how it looks so we're  
**[6:42:14]** going to click on network here and I'm  
**[6:42:17]** going to select I don't know four days  
**[6:42:19]** like this I'm going to click reserve and  
**[6:42:21]** of course we get an error but we did  
**[6:42:24]** point to slash API slash reservations  
**[6:42:26]** with the post and we get the 404 of not  
**[6:42:28]** found so great that's exactly what we  
**[6:42:29]** want because the route does not exist  
**[6:42:31]** yet great great job  
**[6:42:34]** let's continue and let's create our  
**[6:42:36]** slash API slash reservations route so  
**[6:42:38]** I'm going to go ahead and collapse  
**[6:42:40]** everything and I'm gonna go into app API  
**[6:42:43]** and let's create a new folder uh called  
**[6:42:47]** reservations so go ahead and create a  
**[6:42:49]** new folder inside API called  
**[6:42:51]** reservations uh just like that and  
**[6:42:54]** inside of there let's create a new file  
**[6:42:56]** route.ts great and now first things last  
**[6:43:00]** I'd like to import next response from  
**[6:43:04]** next slash server like that let's import  
**[6:43:07]** Prisma from slash app slash lib slash  
**[6:43:11]** Prisma BB and let's import get current  
**[6:43:14]** user from add slash apps access actions  
**[6:43:17]** get current user now I'm gonna export  
**[6:43:19]** async function post make sure you don't  
**[6:43:23]** accidentally write uh export default  
**[6:43:25]** that's what I did once and it breaks  
**[6:43:27]** this route so make sure you do export  
**[6:43:29]** async function post and open the  
**[6:43:31]** function and we're going to write  
**[6:43:33]** request Capital request like this great  
**[6:43:36]** and first let's get the current user so  
**[6:43:38]** go ahead and write current user  
**[6:43:41]** is equal to a weight get current user  
**[6:43:44]** that we imported above if there is no  
**[6:43:47]** current user in this route in that case  
**[6:43:49]** we're going to return uh next response  
**[6:43:53]** that error like that great now let's get  
**[6:43:57]** our body so cons body is equal away  
**[6:44:00]** request dot Json like that now I'm going  
**[6:44:04]** to extract all the values we need from  
**[6:44:06]** the body and that is listing ID start  
**[6:44:10]** date and date to price from body like  
**[6:44:15]** that great and if there is no listing ID  
**[6:44:19]** or if there is no start date or if there  
**[6:44:23]** is no end date or if there is no total  
**[6:44:26]** price we're gonna return next response  
**[6:44:30]** that error like that great and now I'm  
**[6:44:34]** gonna create a listing and reservation  
**[6:44:37]** so the way we're going to do that is  
**[6:44:39]** we're going to update the current  
**[6:44:40]** listing and create a new version  
**[6:44:41]** duration so we have this listing ID  
**[6:44:43]** right here and we're going to use that  
**[6:44:44]** like the following const listing and  
**[6:44:48]** reservation is equal to a weight  
**[6:44:52]** charisma.listing dot update  
**[6:44:55]** where  
**[6:44:58]** ID is equal to listing ID like this and  
**[6:45:01]** data is going to be equal to  
**[6:45:04]** reservations and inside of that you're  
**[6:45:07]** going to write create so we're going to  
**[6:45:08]** automatically link our relation between  
**[6:45:11]** listing and this reservation and it's  
**[6:45:14]** going to have the user ID of current  
**[6:45:16]** user.id it's going to have a start date  
**[6:45:19]** it's going to have end date and it's  
**[6:45:22]** going to have total price just like that  
**[6:45:24]** and in the end all we're going to do is  
**[6:45:26]** return  
**[6:45:27]** nextresponse dot Json listing and  
**[6:45:30]** reservation great so that is our post  
**[6:45:33]** request to create a reservation and  
**[6:45:36]** let's just uh check if we did that  
**[6:45:38]** correctly so I'm gonna go back into  
**[6:45:40]** listings listing client right here so we  
**[6:45:43]** send the total price we send the start  
**[6:45:45]** date and date and listing ID great and  
**[6:45:48]** now I'm just going to refresh this right  
**[6:45:49]** here and I'm gonna prepare my mongodb in  
**[6:45:51]** another tab so we can see if we  
**[6:45:53]** successfully created it or not  
**[6:45:55]** and let's go ahead and let's try and  
**[6:45:57]** select a date range here I'm going to  
**[6:45:59]** click Reserve  
**[6:46:03]** and we get a toast success listing  
**[6:46:06]** Reserve so let's go ahead and refresh  
**[6:46:08]** this right here  
**[6:46:11]** and you can see we have a new  
**[6:46:13]** reservation with total price with start  
**[6:46:15]** date and date created at user ID and  
**[6:46:18]** listing ID great great job okay uh now  
**[6:46:21]** what we have to do is if you go ahead  
**[6:46:23]** and see where I reserved so I picked one  
**[6:46:25]** of these dates we now shouldn't be able  
**[6:46:27]** to pick those dates again because  
**[6:46:29]** they've just been reserved so that is  
**[6:46:31]** what we're gonna do next we're gonna go  
**[6:46:34]** ahead and I'm gonna close everything  
**[6:46:35]** here and I'm gonna go into app actions  
**[6:46:38]** and I'm gonna create a new file called  
**[6:46:40]** get  
**[6:46:41]** reservations.ts so this is going to be  
**[6:46:44]** an action for a server component so not  
**[6:46:46]** an API call so import Prisma  
**[6:46:50]** from add slash app slash lip slash  
**[6:46:52]** Prisma DB like that and let's write the  
**[6:46:55]** interface I parents  
**[6:46:58]** uh we're just going to accept a listing  
**[6:47:00]** ID which is listing ID which is an  
**[6:47:02]** optional string  
**[6:47:03]** user ID which is an optional string or  
**[6:47:06]** author  
**[6:47:08]** author ID which is an optional string so  
**[6:47:10]** we're going to use these params because  
**[6:47:12]** we're going to use this get reservations  
**[6:47:14]** route not only in this screen right here  
**[6:47:17]** but also in our my reservations and my  
**[6:47:21]** trips are out as well so we're gonna  
**[6:47:23]** have to be able to uh query them either  
**[6:47:26]** by this listing if we're loading them  
**[6:47:27]** there by user ID if we are looking at  
**[6:47:31]** let's say my trips or by author ID if we  
**[6:47:35]** are going to query uh in my reservations  
**[6:47:38]** so we can see all the reservations that  
**[6:47:39]** someone else made on our property  
**[6:47:42]** because we are the author of that  
**[6:47:43]** property all right now go ahead and  
**[6:47:45]** write export default async function get  
**[6:47:49]** reservations and inside of that I'm  
**[6:47:53]** going to write params and that's going  
**[6:47:54]** to be equal to I parents with the  
**[6:47:56]** capital P so I parents like that uh this  
**[6:47:59]** basically this will be defined up here  
**[6:48:01]** great and open this function and first  
**[6:48:03]** let's extract all of our parameters so  
**[6:48:05]** that is listing ID user ID and author ID  
**[6:48:08]** from parents like that and then we're  
**[6:48:11]** going to write const query give it an uh  
**[6:48:13]** any type and open an empty object if we  
**[6:48:17]** have a listing ID in that case  
**[6:48:19]** query.listing ID is going to be listing  
**[6:48:22]** ID if you have user ID in that case  
**[6:48:25]** query that user ID is going to be equal  
**[6:48:27]** to user ID like that and if we have  
**[6:48:30]** author I be in that case what we're  
**[6:48:34]** gonna have is query dot listing is equal  
**[6:48:37]** to open object user ID author ID like  
**[6:48:41]** that so you can see depending on whether  
**[6:48:43]** we send a listing ID user ID or author  
**[6:48:45]** ID we're going to query by different  
**[6:48:47]** things so if we send the listing ID  
**[6:48:49]** we're going to find all reservations for  
**[6:48:51]** this single listing that we're looking  
**[6:48:52]** at if we search by user ID we're going  
**[6:48:55]** to find all of the trips a user have and  
**[6:48:58]** if we search for author ID in that case  
**[6:49:00]** we're going to search for all of the  
**[6:49:02]** reservations that other users made for  
**[6:49:05]** our listings great and now that we have  
**[6:49:08]** that we can start and write our  
**[6:49:11]** reservation bench function so write cons  
**[6:49:13]** reservations is equal to 08 Prisma dot  
**[6:49:17]** reservation dot find many  
**[6:49:21]** and you're just gonna write where is  
**[6:49:23]** equal to query which we modified up  
**[6:49:25]** there we're going to write include  
**[6:49:27]** listings to be true and we're also going  
**[6:49:30]** to order by we're gonna order by created  
**[6:49:34]** at to be the sending great and  
**[6:49:37]** technically all we can do now is uh  
**[6:49:40]** return save return reservations but you  
**[6:49:42]** already know that we're gonna get some  
**[6:49:43]** errors because we are sending date  
**[6:49:45]** objects so instead of that let's write  
**[6:49:47]** const  
**[6:49:49]** safe reservations and write  
**[6:49:51]** reservations.map  
**[6:49:56]** reservation and go ahead and open an  
**[6:49:59]** immediate object so inside of here I can  
**[6:50:02]** just spread the current reservation like  
**[6:50:04]** that and first thing I'm going to fix  
**[6:50:06]** the created ad which is going to be  
**[6:50:08]** reservation dot created at dot to ISO  
**[6:50:12]** string like that below that I'm going to  
**[6:50:14]** fix start date which is reservation dot  
**[6:50:17]** start date.2 ISO string as well then I'm  
**[6:50:21]** going to do the same for end date so  
**[6:50:23]** reservation dot end date.2 ISO string  
**[6:50:26]** like that and then I'm gonna fix the  
**[6:50:29]** listing so I'm going to open an object  
**[6:50:31]** for listing and inside of that I'm going  
**[6:50:33]** to spread reservation dot listing like  
**[6:50:36]** that and I'm going to fix create an ad  
**[6:50:38]** to be  
**[6:50:41]** reservation.listing dot created at dot  
**[6:50:44]** two ISO string as well great great job  
**[6:50:47]** and now we can use that safe  
**[6:50:50]** reservations to return save reservations  
**[6:50:53]** like that and one thing I want to do is  
**[6:50:56]** I want to have this in a try and catch  
**[6:50:58]** block so I'm gonna go here to the top  
**[6:51:00]** and just before we extract our  
**[6:51:02]** parameters just write try to open this  
**[6:51:04]** block and before we return I'm gonna end  
**[6:51:08]** that block and then we can uh select all  
**[6:51:10]** of this and just indent it so it's clear  
**[6:51:12]** that this is in the try block great and  
**[6:51:15]** I'm gonna write catch error give it a  
**[6:51:18]** type of any and we're gonna do throw new  
**[6:51:21]** error error like this if anything goes  
**[6:51:25]** wrong great great job so just to recap  
**[6:51:28]** we're getting listing user ID out ready  
**[6:51:30]** depending on that we create a different  
**[6:51:32]** query we find all of the reservations  
**[6:51:34]** depending on that query we included the  
**[6:51:36]** listing because we're going to need it  
**[6:51:37]** in one of the cases we order by created  
**[6:51:40]** add and we sanitize the date objects so  
**[6:51:43]** we don't get any uh errors regarding  
**[6:51:45]** that great and now we can go back into  
**[6:51:49]** our app into uh listings  
**[6:51:53]** page.tsx and I'm gonna go and I'm gonna  
**[6:51:56]** call those reservations so right below  
**[6:51:58]** this listing I'm going to write const  
**[6:51:59]** reservations is equal to a weight get  
**[6:52:03]** reservations like this I'm gonna pass in  
**[6:52:06]** parents from that and in this case our  
**[6:52:08]** parents is just a listing ID so if you  
**[6:52:10]** look at the code  
**[6:52:11]** what they're going to do is we're going  
**[6:52:12]** to search reservations for this current  
**[6:52:14]** listing and then we can use these  
**[6:52:16]** reservations uh to pass them in this  
**[6:52:19]** listing clients the reservations is  
**[6:52:21]** going to be equal to reservations uh  
**[6:52:23]** liked it and of course we get an error  
**[6:52:24]** because we sanitize our string but in  
**[6:52:27]** listing a client if you go ahead and go  
**[6:52:29]** into listings ID listing client right  
**[6:52:32]** here you can see that we expect an array  
**[6:52:34]** of reservations so we're just going to  
**[6:52:37]** fix that and instead of reservation  
**[6:52:38]** we're going to write safe reservation so  
**[6:52:40]** for that we have to go back  
**[6:52:42]** into here types right here and just go  
**[6:52:46]** ahead and create export type save  
**[6:52:50]** reservation  
**[6:52:52]** like that and just write omit open  
**[6:52:54]** pointy brackets  
**[6:52:57]** for the first parameter I'm gonna write  
**[6:52:59]** reservation which you can import from ad  
**[6:53:01]** slash at Prisma slash crime right here  
**[6:53:04]** and for the second I'm going to write  
**[6:53:06]** created at  
**[6:53:08]** by start date by end date and we're  
**[6:53:13]** gonna also fight listing like that great  
**[6:53:16]** just type in and signed and open an  
**[6:53:18]** object and let's write created at is  
**[6:53:20]** going to be a string start date is going  
**[6:53:23]** to be a string and date is going to be a  
**[6:53:26]** string and the listing is going to be  
**[6:53:29]** safe listing which we defined here above  
**[6:53:32]** great and now we can go back into  
**[6:53:35]** listing the client right here and  
**[6:53:38]** instead of reservation we're going to  
**[6:53:39]** use Save reservation which you can  
**[6:53:41]** import uh from let's see where we import  
**[6:53:45]** that from add slash app slash types  
**[6:53:47]** right here where we also have our save  
**[6:53:50]** user and safe listing and you can remove  
**[6:53:52]** this import reservation from Prisma  
**[6:53:53]** slash client and now the error Here Is  
**[6:53:57]** Gone great and I'm just going to refresh  
**[6:53:58]** this page now  
**[6:54:01]** and now I'm gonna check uh if I can  
**[6:54:04]** still book over at my reservation so  
**[6:54:06]** let's see in database I created the  
**[6:54:09]** start date uh in the fourth month first  
**[6:54:12]** of April to 5th of April I think if I'm  
**[6:54:15]** reading this correctly  
**[6:54:17]** and if I try you can see that I have a  
**[6:54:20]** blocked out reservation right here let's  
**[6:54:22]** see if that is correct uh yes I think  
**[6:54:24]** that that is correct I'm going to try  
**[6:54:25]** again so we're going to select 16th to  
**[6:54:27]** 19th I'm gonna click Reserve  
**[6:54:30]** right here  
**[6:54:31]** and I'm going to refresh  
**[6:54:34]** you don't have to worry that we are  
**[6:54:35]** refreshing right now uh that is because  
**[6:54:38]** later we're gonna redirect to a  
**[6:54:40]** different route and you can see that I  
**[6:54:42]** have 16 to 19 books great and if I try  
**[6:54:45]** 24 to 27th and click Reserve again and  
**[6:54:49]** refresh  
**[6:54:51]** let's see if that is booked as well  
**[6:54:57]** uh great amazing amazing job you  
**[6:55:00]** finished uh creating reservations and  
**[6:55:02]** loading reservations  
**[6:55:06]** let's continue and let's create our  
**[6:55:09]** slash trips route right here so we can  
**[6:55:11]** actually see how we redirected that in  
**[6:55:14]** action so I'm going to start by  
**[6:55:16]** collapsing everything here and in my app  
**[6:55:19]** folder I'm going to create a new folder  
**[6:55:21]** called trips like that and inside of  
**[6:55:24]** there I'm going to create a new file  
**[6:55:26]** called  
**[6:55:27]** page.dsx great and now inside of there  
**[6:55:31]** what I'm gonna do is I'm gonna import a  
**[6:55:33]** couple of stuff so first we're gonna  
**[6:55:35]** import empty state from dot dot slash  
**[6:55:38]** components slash empty state I'm going  
**[6:55:40]** to import client only from DOTA slash  
**[6:55:43]** components client only I'm going to  
**[6:55:44]** import get current user from dot dot  
**[6:55:47]** slash actions get current user I'm going  
**[6:55:49]** to import that reservations  
**[6:55:52]** from data slash actions slash get  
**[6:55:54]** graduations and I'm going to write this  
**[6:55:57]** component name so constrips the page is  
**[6:56:00]** going to be a synchronous and it is a  
**[6:56:02]** server component so we're not going to  
**[6:56:04]** write use client at the top and first  
**[6:56:06]** thing I'm going to write here is const  
**[6:56:08]** current in user is equal to away yet  
**[6:56:11]** current user like that and if there is  
**[6:56:14]** no current user which actually should  
**[6:56:16]** not happen because we're going to use  
**[6:56:17]** the middleware that is going to protect  
**[6:56:19]** this route from annotating users but  
**[6:56:22]** just in case let's write return  
**[6:56:24]** statement here and let's wrap this in  
**[6:56:27]** client only like that and inside I'm  
**[6:56:29]** going to use empty State component  
**[6:56:32]** which we have imported here at the top  
**[6:56:34]** and I'm going to write a title of  
**[6:56:36]** unauthorized  
**[6:56:38]** and a subtitle of please plug in like  
**[6:56:42]** that great and now I'm gonna call our  
**[6:56:46]** reservations so const reservations is  
**[6:56:49]** equal to a weight get reservations from  
**[6:56:52]** our action imported above and if you  
**[6:56:54]** remember it accepts a different  
**[6:56:56]** parameter so in in this case I'm going  
**[6:56:58]** to write user ID  
**[6:57:00]** I'm just gonna collapse this so user ID  
**[6:57:02]** is going to be current  
**[6:57:04]** user.id like that great uh and what I'm  
**[6:57:09]** gonna write next is an empathy state if  
**[6:57:10]** there is no reservations that this  
**[6:57:12]** current user made so I'm going to write  
**[6:57:14]** if reservations that length is equal to  
**[6:57:18]** zero in that case I'm going to return  
**[6:57:20]** again client only  
**[6:57:23]** empty state  
**[6:57:26]** and we're gonna write for the title here  
**[6:57:29]** is no trips account and for subtitle  
**[6:57:33]** I'm gonna write looks like you haven't  
**[6:57:36]** reserved  
**[6:57:38]** any trips like that great and now for  
**[6:57:42]** the final return function if there are  
**[6:57:45]** reservations that this user made we're  
**[6:57:47]** gonna return  
**[6:57:48]** again client only  
**[6:57:51]** and inside of that I'm going to write  
**[6:57:53]** Crips client  
**[6:57:56]** like this and I'm gonna pass it a couple  
**[6:57:58]** of props so it's going to have  
**[6:57:59]** reservations  
**[6:58:02]** and it's gonna have current user  
**[6:58:05]** like that and if we save of course we're  
**[6:58:08]** going to get an error because this trips  
**[6:58:09]** client does not exist so inside the  
**[6:58:12]** strips folder I'm going to create a new  
**[6:58:13]** file trips client  
**[6:58:16]** that's the SX adjust like that and first  
**[6:58:20]** I'm just going to fix the error so it  
**[6:58:22]** trips client like this and I'm going to  
**[6:58:25]** write a div my trips like this and we  
**[6:58:29]** can go back into page.tsx in the trip  
**[6:58:31]** folder  
**[6:58:33]** and just import that at the top uh right  
**[6:58:36]** here like that great and now uh what I'm  
**[6:58:40]** gonna do is I'm just gonna add a slash  
**[6:58:42]** trips to this sidebar here so let's go  
**[6:58:44]** into uh components navbar user menu  
**[6:58:49]** right here and for my trips instead of  
**[6:58:52]** an empty function I'm going to write  
**[6:58:53]** router and make sure you import the  
**[6:58:56]** router so here at the top I'm going to  
**[6:58:59]** add  
**[6:59:00]** const router it will use router from  
**[6:59:03]** next slash navigation so just make sure  
**[6:59:05]** you import it from next slash navigation  
**[6:59:07]** and not next slash a router great and  
**[6:59:11]** now that we have the router in this  
**[6:59:13]** empty function which says my trips I'm  
**[6:59:15]** going to write router.push  
**[6:59:17]** and I'm going to write the slash trips  
**[6:59:19]** like this great so now after I've saved  
**[6:59:23]** that I can try and click on trips  
**[6:59:26]** I'm gonna try and refresh first maybe it  
**[6:59:28]** has not updated yet  
**[6:59:31]** so let's just wait for this to compile  
**[6:59:32]** and I'm gonna click here for click on  
**[6:59:34]** trips and uh in a moment we should be  
**[6:59:37]** redirected uh to slash trips uh okay and  
**[6:59:41]** we get an error so let's go back into  
**[6:59:43]** our uh pages so back into trips page.tsx  
**[6:59:48]** and yes we have the trips page but we  
**[6:59:50]** have not exported it so just make sure  
**[6:59:52]** that you are in the trips folder so in  
**[6:59:55]** app folder trips folder page.psx oops  
**[6:59:58]** and just make sure at the bottom you  
**[7:00:01]** write export default tricks page like  
**[7:00:04]** that great and now this error should go  
**[7:00:08]** away let's just wait a second for this  
**[7:00:10]** to recompile  
**[7:00:13]** all right any moment now and there we go  
**[7:00:15]** we can see my trips right here so what  
**[7:00:18]** does that mean that means we bypassed  
**[7:00:20]** this current user so we are logged in  
**[7:00:22]** and there is no empty reservations  
**[7:00:24]** because we actually did make some  
**[7:00:26]** reservations uh in you can see that I  
**[7:00:28]** have a bunch of reservations here and  
**[7:00:30]** they all share the same user ID and that  
**[7:00:34]** is the current user that I'm logged in  
**[7:00:35]** with great and now let's go and let's  
**[7:00:38]** edit this Trip's client component right  
**[7:00:41]** here and don't worry we're not gonna  
**[7:00:43]** need to create any new components we're  
**[7:00:45]** going to reuse our listening card  
**[7:00:46]** component so first let's just write an  
**[7:00:49]** interface Trips Trips client props like  
**[7:00:53]** that and I'm gonna write reservations to  
**[7:00:56]** be a safe reservation which you can  
**[7:00:58]** import from dot dot slash types  
**[7:01:00]** and the next one is going to be current  
**[7:01:02]** user which is an optional type of safety  
**[7:01:06]** user  
**[7:01:07]** or now like that great now let's just  
**[7:01:11]** assign these props so react.fc  
**[7:01:15]** is equal to tricks client drops like  
**[7:01:19]** that and just extract these values so  
**[7:01:21]** reservations and current user like that  
**[7:01:24]** all right and now  
**[7:01:27]** uh first things first let's replace this  
**[7:01:30]** tip with container like this you can  
**[7:01:32]** import that from dot slash  
**[7:01:34]** components dot slash component slash  
**[7:01:37]** container here or you can use the uh app  
**[7:01:39]** abbreviation if you want to  
**[7:01:42]** all right so like this and inside of  
**[7:01:45]** this container I'm going to import  
**[7:01:45]** heading also from data slash components  
**[7:01:48]** slash heading it is a self-closing tab  
**[7:01:50]** let's give it a title of trips and  
**[7:01:52]** subtitle of uh where you've been and  
**[7:01:56]** where you're going like that  
**[7:01:59]** and if we save that we should get that  
**[7:02:02]** new heading inside our container great  
**[7:02:04]** great job all right  
**[7:02:07]** and now we're going to write a div just  
**[7:02:10]** below this setting right here and we're  
**[7:02:13]** going to give it the following class  
**[7:02:14]** names so right class name  
**[7:02:16]** and class names are going to be  
**[7:02:18]** mp-10 grid grid Dash call slash 1 SM  
**[7:02:24]** grid dashboard two MB grid Dash course  
**[7:02:28]** Dash three LG grid Dash calls Dash four  
**[7:02:34]** Excel grid Dash course Dash five to  
**[7:02:38]** excel grid Dash calls dash six and get  
**[7:02:42]** Dash 8 like that great and before we map  
**[7:02:46]** over our reservations right here I'm  
**[7:02:48]** gonna write a couple of actions here so  
**[7:02:51]** first let's also import our router so go  
**[7:02:54]** ahead to the top and right import uh  
**[7:02:58]** use router  
**[7:03:01]** from at next slash sorry from next slash  
**[7:03:06]** navigation like that and since we're  
**[7:03:09]** using a hook here make sure to mark this  
**[7:03:11]** component as client at the top great and  
**[7:03:15]** now we can go here before the return and  
**[7:03:18]** write const router is equal to use  
**[7:03:20]** router like that just confirm you're  
**[7:03:22]** importing the router from next slash  
**[7:03:24]** navigation all right below that I'm  
**[7:03:26]** going to add a State field so const the  
**[7:03:28]** leaping ID  
**[7:03:31]** ID and set deleting ID is going to be  
**[7:03:34]** equal use state from react and by  
**[7:03:38]** default is just going to be an empty  
**[7:03:40]** string like that and you can import new  
**[7:03:42]** state from react I'm going to add it  
**[7:03:44]** right here to the top and now I'm going  
**[7:03:45]** to write my on cancel function so const  
**[7:03:48]** on cancel  
**[7:03:50]** it's going to be use callback but you  
**[7:03:52]** can also import from react right here at  
**[7:03:54]** the top  
**[7:03:55]** and uh what this is going to accept is  
**[7:03:58]** an ID of type of string like that open a  
**[7:04:01]** function don't forget the dependency  
**[7:04:03]** array and first things first we're gonna  
**[7:04:05]** add set deleting ID to be this ID from  
**[7:04:08]** our parameters right here in this  
**[7:04:10]** function and then we're going to write  
**[7:04:12]** axis which you can import from axios I'm  
**[7:04:15]** going to add it to the top right here  
**[7:04:17]** and write axis dot delete this routing  
**[7:04:20]** does not exist yet but we're going to  
**[7:04:21]** create it in the next part so just write  
**[7:04:23]** this template liberal strings right here  
**[7:04:25]** slash API slash reservations slash and  
**[7:04:29]** open a special object ID like that and  
**[7:04:32]** then write dot 10 open a function and  
**[7:04:36]** we're going to write post which you can  
**[7:04:38]** import from react Dash hot Dash those  
**[7:04:41]** I'm going to add that to the top here  
**[7:04:43]** and we're going to write post that  
**[7:04:44]** success  
**[7:04:45]** uh reservation cancel it like that and  
**[7:04:49]** I'm gonna write dot catch error  
**[7:04:53]** and I'm going to write those dot error  
**[7:04:55]** error question mark dot response  
**[7:04:59]** question mark dot data question mark dot  
**[7:05:02]** error like that so we read the actual  
**[7:05:04]** error from the API call and on the right  
**[7:05:06]** Dot finally here  
**[7:05:10]** uh we're just gonna write set deleting  
**[7:05:12]** ID to just be an empty string again  
**[7:05:14]** great and let's just not forget uh to  
**[7:05:19]** also call uh not here but after in this  
**[7:05:23]** dot then where we send the toast.success  
**[7:05:25]** make sure you write router dot refresh  
**[7:05:27]** like this so we get the most up-to-date  
**[7:05:29]** data here and that means we have to add  
**[7:05:31]** router to our list of dependency uh  
**[7:05:34]** array great great job and now we can go  
**[7:05:37]** back here and inside this grid div open  
**[7:05:40]** uh object and write reservations dot map  
**[7:05:45]** reservation  
**[7:05:47]** and you can just go ahead  
**[7:05:49]** and immediately return a listing  
**[7:05:54]** card which you can import from you're  
**[7:05:56]** gonna see now I'm gonna go to the top  
**[7:05:58]** make sure you just indent this a little  
**[7:06:01]** bit okay so you can import listing card  
**[7:06:02]** from dot dot slash components slash  
**[7:06:04]** listing slash listing card we already  
**[7:06:06]** use this in our index page so we can  
**[7:06:08]** reuse it here and remember we added some  
**[7:06:12]** additional secondary labels here you can  
**[7:06:14]** see it has action ID it has action label  
**[7:06:16]** on action and we didn't use that until  
**[7:06:18]** now we also didn't use the reservation  
**[7:06:20]** so we're gonna use all of that now we're  
**[7:06:22]** going to write key reservation dot ID  
**[7:06:26]** we're going to write data to be  
**[7:06:29]** reservation dot listing we're gonna  
**[7:06:33]** write reservation  
**[7:06:35]** uh to be reservation we're gonna say  
**[7:06:39]** action ID is equal to reservation dot ID  
**[7:06:45]** on action is going to be  
**[7:06:48]** on cancel  
**[7:06:51]** uh disabled is going to be deleting ID  
**[7:06:55]** is equal  
**[7:06:57]** to reservation dot ID  
**[7:07:00]** action label is going to be cancel  
**[7:07:03]** reservation and current user is just  
**[7:07:07]** going to be passed as current user like  
**[7:07:09]** that and let's just save this now and  
**[7:07:11]** see if we load our trips and you can see  
**[7:07:14]** I created a couple of trips here from  
**[7:07:17]** May 1st to May 4th from April 24th to  
**[7:07:20]** April 27 from April 2nd to April 6th so  
**[7:07:23]** I have a bunch of reservations here for  
**[7:07:25]** the same listing uh great and  
**[7:07:29]** uh see we have an error here which says  
**[7:07:32]** the safe reservation is not the same  
**[7:07:33]** number the type of a reservation and  
**[7:07:34]** undefi so let me just go ahead and  
**[7:07:37]** quickly resolve that  
**[7:07:38]** so it's a very simple fix let's go into  
**[7:07:41]** our components into listings and listing  
**[7:07:44]** a card and here  
**[7:07:46]** instead of writing reservation we're  
**[7:07:49]** going to use Save reservation because we  
**[7:07:51]** created that in the previous part so  
**[7:07:54]** just write save reservation here when  
**[7:07:56]** you can import it from ads types so now  
**[7:07:58]** you should have safe listing save  
**[7:07:59]** reservation and save user here and you  
**[7:08:01]** can entirely remove these imports from  
**[7:08:03]** Prisma slash client right here great  
**[7:08:07]** great job now if for any reason you're  
**[7:08:10]** not seeing cancel a reservation here so  
**[7:08:13]** if this is not appearing for you or if  
**[7:08:15]** these dates are not appearing for you uh  
**[7:08:17]** let's go back into listing card and  
**[7:08:19]** let's see why they should appear so we  
**[7:08:21]** have this props reservation on action  
**[7:08:23]** disabled action label action ID and  
**[7:08:26]** current user so all of those actions are  
**[7:08:28]** needed uh  
**[7:08:30]** to display these items right here so in  
**[7:08:33]** order to have handle cancel we have this  
**[7:08:36]** on action prop right for price we if  
**[7:08:40]** there is a past reservation we're going  
**[7:08:41]** to use the total reservation price you  
**[7:08:43]** can see in database that is a calculated  
**[7:08:45]** reservation by the nightly price times  
**[7:08:47]** how many how long this start and end  
**[7:08:49]** date lasts right but if we are at our  
**[7:08:52]** index page you can see that since we're  
**[7:08:54]** not passing any reservation there  
**[7:08:57]** uh what's gonna happen is you're just  
**[7:08:59]** gonna see the nightly price see see we  
**[7:09:01]** here we have a thousand dollars per  
**[7:09:04]** night right but if I go into my uh trips  
**[7:09:08]** you can see that I have three thousand  
**[7:09:10]** three thousand three thousand four  
**[7:09:11]** thousand so it's a multiplied price  
**[7:09:13]** right and let's see where this actually  
**[7:09:15]** displays so yeah this button displays if  
**[7:09:17]** you have on action and on label and uh  
**[7:09:20]** this reservation so you should not see  
**[7:09:23]** the label per night because this is not  
**[7:09:25]** per night so we uh hide this if it is a  
**[7:09:28]** reservation type and instead of this  
**[7:09:30]** playing category here if we have a  
**[7:09:32]** reservation date which is a constant we  
**[7:09:34]** defined here which also depends on the  
**[7:09:36]** reservation prop where we calculate uh  
**[7:09:38]** the format uh here great so if you for  
**[7:09:41]** any reason you're not seeing this  
**[7:09:42]** exactly as I am just go into your  
**[7:09:44]** listing card and make sure that you have  
**[7:09:47]** all of this uh the same as me great  
**[7:09:50]** great job uh and now what I want to do  
**[7:09:53]** is I wanna add uh I want to go back into  
**[7:09:59]** components  
**[7:10:01]** listings listing reservation right here  
**[7:10:04]** let me see if I did that correctly sorry  
**[7:10:05]** not here but let's go back uh into our  
**[7:10:09]** listings listing a client here great and  
**[7:10:11]** here is the function we have uh oncreate  
**[7:10:15]** reservation and remember I added a  
**[7:10:17]** comment here so instead of router that  
**[7:10:19]** refresh what I'm going to do is I'm  
**[7:10:21]** gonna write router that push slash trips  
**[7:10:23]** right here and I'm Gonna Save that and  
**[7:10:25]** I'm gonna refresh this page  
**[7:10:28]** and now I'm going to create a  
**[7:10:29]** reservation for this listing that I have  
**[7:10:32]** right here so just let's wait a second  
**[7:10:34]** for this to compile  
**[7:10:38]** all right and I'm going to go ahead here  
**[7:10:40]** I'm going to select from 9th to 12th and  
**[7:10:43]** I'm gonna click Reserve  
**[7:10:45]** and after that  
**[7:10:47]** I am redirected and I'm right here and  
**[7:10:50]** you can see from 9 to 12 right here  
**[7:10:53]** amazing so in the next part we're going  
**[7:10:55]** to create an option to cancel this  
**[7:10:57]** reservation great job  
**[7:11:00]** so in this part we're going to create a  
**[7:11:02]** route that is actually going to be able  
**[7:11:04]** to cancel this reservation because if  
**[7:11:06]** you try and click right now we're going  
**[7:11:08]** to get an error that something went  
**[7:11:10]** wrong because  
**[7:11:11]** um there is no API that exists there and  
**[7:11:13]** we're also going to create a slash my  
**[7:11:15]** reservations route right here so let's  
**[7:11:17]** go ahead and let's uh close everything  
**[7:11:20]** and I'm gonna go into app into API into  
**[7:11:23]** reservations and I'm going to create a  
**[7:11:25]** new folder square brackets reservation  
**[7:11:29]** ID like that and inside of that I'm  
**[7:11:31]** going to create a new file  
**[7:11:33]** route.ds great so first let's import  
**[7:11:37]** next  
**[7:11:39]** response from next slash server let's  
**[7:11:42]** import that current user from add slash  
**[7:11:45]** app actions get current user and let's  
**[7:11:47]** import Prisma from add slash add slash  
**[7:11:51]** Libs Prisma BB like that great now I'm  
**[7:11:55]** going to write some uh interface for  
**[7:11:57]** this so interface I parents is going to  
**[7:12:00]** be reservation ID question mark string  
**[7:12:03]** like that and now let's write export  
**[7:12:06]** async function delete so just make sure  
**[7:12:10]** you don't accidentally write export  
**[7:12:11]** default make sure it's export async  
**[7:12:14]** function delete right here and inside of  
**[7:12:16]** that write a request which is a type of  
**[7:12:18]** request and the structure params and  
**[7:12:22]** give it a type of params I parents which  
**[7:12:25]** we defined right here at the top great  
**[7:12:28]** now open this function and first let's  
**[7:12:31]** fetch the current user so cons current  
**[7:12:33]** user is equal await get current user  
**[7:12:36]** like that if there is no current user  
**[7:12:40]** in that case  
**[7:12:41]** we're going to return  
**[7:12:43]** nextresponse dot error like that and now  
**[7:12:47]** let's just extract the reservation ID so  
**[7:12:50]** right const reservation ID is equal from  
**[7:12:54]** parents like that great now let's check  
**[7:12:57]** the if this reservation ID is valid so  
**[7:13:00]** if there is no reservation ID or if type  
**[7:13:03]** of reservation ID is not equal the  
**[7:13:06]** string in that case we're gonna throw  
**[7:13:09]** new error invalid ID like that great and  
**[7:13:14]** now let's just write const reservation  
**[7:13:16]** is equal to await Prisma dot reservation  
**[7:13:20]** dot delete many the reason we want  
**[7:13:23]** delete many is because we're going to  
**[7:13:25]** use some special queries with that so go  
**[7:13:27]** ahead and write where  
**[7:13:28]** ID is equal to reservation ID and then  
**[7:13:33]** just after this ID  
**[7:13:36]** you're going to write capital or like  
**[7:13:39]** this and open an array and first object  
**[7:13:41]** is going to be user ID current user.id  
**[7:13:45]** and just below that  
**[7:13:47]** um sorry which is just below that open  
**[7:13:49]** another object and write listing open an  
**[7:13:53]** object inside user ID current user dot  
**[7:13:57]** ID so what does this mean well we want  
**[7:14:00]** to ensure that the only people who are  
**[7:14:02]** able to delete a reservation is either  
**[7:14:04]** the creator of reservation or the  
**[7:14:07]** creator of the listing that the  
**[7:14:10]** reservation is on so we want to enable  
**[7:14:12]** the owner of this house in Sweden to be  
**[7:14:15]** able to cancel any reservations that was  
**[7:14:17]** made on their property and we also want  
**[7:14:20]** to enable the person who made the  
**[7:14:21]** reservation in my case me to also cancel  
**[7:14:24]** my very own reservation great and you  
**[7:14:26]** can just return nextresponse.json  
**[7:14:31]** reservation like that great and now if  
**[7:14:36]** you refresh this you can actually try  
**[7:14:38]** and delete the reservation and let's see  
**[7:14:41]** where the the code for that is so you  
**[7:14:43]** can go into Trips Trips client right  
**[7:14:45]** here and this is where we have it so we  
**[7:14:48]** call axis dot delete API slash  
**[7:14:50]** reservations and we pass the ID of the  
**[7:14:52]** reservation here so I'm gonna head and  
**[7:14:55]** click uh cancel reservation on this  
**[7:14:57]** Europe Croatia reservation  
**[7:15:00]** let's just wait a second okay and we get  
**[7:15:02]** an error let's see uh what that is about  
**[7:15:05]** okay uh I'll just refresh my page uh I  
**[7:15:08]** don't think there's anything wrong I  
**[7:15:10]** think this is just a development error  
**[7:15:12]** so let me try again  
**[7:15:17]** and just like that we get a reservation  
**[7:15:19]** canceled and it's removed from here so  
**[7:15:21]** the error was absolutely nothing it  
**[7:15:23]** might not even happen to you uh it was  
**[7:15:25]** just a development issue I probably did  
**[7:15:27]** not refresh uh on time great and you can  
**[7:15:30]** try and remove other reservations so I'm  
**[7:15:32]** going to try and remove this one you can  
**[7:15:34]** see how it's just less and less and one  
**[7:15:36]** cool thing I want to show you right here  
**[7:15:38]** so I'm gonna cancel this one and I have  
**[7:15:40]** this reservation from April 2nd to April  
**[7:15:42]** 6th so let's go into this reservation  
**[7:15:44]** right here and I want to show you  
**[7:15:46]** something so just a second so this loads  
**[7:15:48]** right here  
**[7:15:50]** all right uh and I'm gonna go here into  
**[7:15:53]** the calendar in April and you can see  
**[7:15:56]** how I have blocked out the dates from  
**[7:15:59]** second to sixth because the reservation  
**[7:16:00]** exists but if I go into my trips right  
**[7:16:03]** here  
**[7:16:04]** and if I cancel this reservation here  
**[7:16:07]** and if I go back and select uh the very  
**[7:16:11]** same Sweden  
**[7:16:13]** um listing let's just wait for this at a  
**[7:16:16]** slash route to load if I go back into  
**[7:16:19]** this Sweden listing here and if I go  
**[7:16:21]** into April you can see that I can now  
**[7:16:23]** select these fields so I think that's  
**[7:16:25]** really really cool let me try again  
**[7:16:26]** let's try it from 16th to 22nd and click  
**[7:16:29]** Reserve  
**[7:16:31]** all right now I'm going to get  
**[7:16:33]** redirected here so from 16 to 22nd and  
**[7:16:36]** if I go back here you can see that this  
**[7:16:38]** entire week uh is booked right and I  
**[7:16:41]** cannot select and Reserve anything uh uh  
**[7:16:44]** in this range but if I go back into my  
**[7:16:46]** trips right here and if I cancel the  
**[7:16:48]** reservation  
**[7:16:50]** and then go back  
**[7:16:52]** to my uh listings and click on Europe  
**[7:16:55]** Sweden again  
**[7:16:57]** you can see that it's completely freed  
**[7:16:59]** up uh this booking great that's exactly  
**[7:17:02]** uh what I wanted to do all right and now  
**[7:17:05]** what I want to do is I want to create  
**[7:17:06]** this my reservations page so in order to  
**[7:17:09]** do that I'm going to collapse everything  
**[7:17:11]** again and we're going to do a pretty  
**[7:17:13]** similar thing that we did with uh trips  
**[7:17:16]** folder right here so go ahead and create  
**[7:17:17]** a new folder and we're going to call it  
**[7:17:19]** reservations like that and inside of  
**[7:17:22]** that uh create a new file page dot the  
**[7:17:25]** SX like this great  
**[7:17:28]** and now you can actually uh let's  
**[7:17:30]** actually just write something here so  
**[7:17:32]** first things first let's import empty  
**[7:17:35]** state from dot slash components uh empty  
**[7:17:38]** State let's import the client only from  
**[7:17:41]** that components client only let's import  
**[7:17:43]** get current user from action screen user  
**[7:17:47]** and let's import uh get reservations  
**[7:17:50]** from dot dot actions get reservations  
**[7:17:52]** good and now I'm going to write const  
**[7:17:55]** reservations page  
**[7:17:58]** which is going to be a synchronous  
**[7:18:00]** function  
**[7:18:03]** like this and just make sure you export  
**[7:18:05]** default reservations page as well  
**[7:18:09]** and inside of here of course I'm going  
**[7:18:10]** to patch the current user so away get  
**[7:18:13]** current user so very similar to what we  
**[7:18:15]** did in the trips page if there is no  
**[7:18:16]** current user  
**[7:18:18]** we're going to return a client only  
**[7:18:21]** component so client only like this and  
**[7:18:23]** inside of that I'm going to add empty  
**[7:18:25]** state  
**[7:18:28]** and write title  
**[7:18:30]** unauthorized  
**[7:18:33]** subtitle please log in like that great  
**[7:18:37]** and now uh after this if it was I can  
**[7:18:41]** fetch my reservations but be very  
**[7:18:43]** careful how about to do this so const  
**[7:18:45]** reservations  
**[7:18:48]** is equal to away get reservations  
**[7:18:52]** and remember we can uh pass different  
**[7:18:55]** parameters here so our parameters can  
**[7:18:58]** either be listing ID user ID or author  
**[7:19:00]** ID so in this case we're going to pass  
**[7:19:01]** author ID because we want to load all  
**[7:19:04]** reservations on our listings not our  
**[7:19:06]** trips but all the reservations that  
**[7:19:08]** other people have made on our listings  
**[7:19:10]** so just write author ID current user dot  
**[7:19:14]** ID like that great now let's write the  
**[7:19:16]** empty state so if reservations dot  
**[7:19:19]** length is equal to zero return client  
**[7:19:23]** only again  
**[7:19:24]** and inside of that we're going to write  
**[7:19:26]** another empty state  
**[7:19:30]** and we're going to give it a title and  
**[7:19:33]** subtitle so go ahead and write title to  
**[7:19:35]** be No Reservations found and subtitle  
**[7:19:40]** do looks like you have No Reservations  
**[7:19:43]** on your properties like that great  
**[7:19:48]** and in our uh final return  
**[7:19:53]** we're gonna write plant only like this  
**[7:19:56]** again and for now I'm just gonna say uh  
**[7:20:00]** reservations client like this and we're  
**[7:20:03]** gonna pass it reservations so very  
**[7:20:06]** similar to what we did with trips  
**[7:20:09]** reservations and current user current  
**[7:20:13]** user like that great and now I'm gonna  
**[7:20:16]** go here and just write reservations  
**[7:20:19]** client that's the SX  
**[7:20:22]** and I'm just going to fix the error  
**[7:20:24]** so reservations client  
**[7:20:27]** and just div  
**[7:20:29]** iterations on my properties like that  
**[7:20:32]** great and now we can go back into  
**[7:20:33]** reservations folder page that PSX and  
**[7:20:36]** just import this right here at the top  
**[7:20:39]** so reservations client from dot slash  
**[7:20:42]** reservations a client great and now I  
**[7:20:44]** want to enable that route when we click  
**[7:20:46]** on my reservations here so I'm going to  
**[7:20:48]** go uh into components into navbar into  
**[7:20:51]** user menu right here and just the same  
**[7:20:54]** as we did with router push trips we're  
**[7:20:56]** going to copy that and paste it in my  
**[7:20:58]** reservations here so rather that push  
**[7:21:01]** slash reservations like this basically  
**[7:21:04]** the same name that you added this folder  
**[7:21:06]** right here reservations great I'm going  
**[7:21:08]** to save this I'm going to refresh once  
**[7:21:12]** and after this has compiled let's just  
**[7:21:16]** wait a second so everything is ready a  
**[7:21:19]** couple of more seconds should do all  
**[7:21:21]** right and now once I click on my  
**[7:21:23]** reservations  
**[7:21:25]** and wait for the page to compile don't  
**[7:21:27]** worry that everything is so slow in  
**[7:21:28]** development this is because we have not  
**[7:21:30]** uh compiled these Pages beforehand in  
**[7:21:34]** production everything is going to be  
**[7:21:35]** compiled and you can basically see how  
**[7:21:37]** we have the empty State No Reservations  
**[7:21:39]** found looks like you have No  
**[7:21:41]** Reservations on your properties uh great  
**[7:21:43]** you can actually also check my trips and  
**[7:21:46]** I think since we removed you should get  
**[7:21:48]** the same empty message but let's focus  
**[7:21:49]** on my reservations so just ensure that  
**[7:21:52]** you're in the slash reservations route  
**[7:21:54]** right here great and now let's go ahead  
**[7:21:57]** and let's create this reservations  
**[7:21:59]** client the component so go to the top  
**[7:22:01]** and just write use client here and you  
**[7:22:04]** can import  
**[7:22:05]** toast from react Dash hot Dash toast you  
**[7:22:09]** can import axios from axios  
**[7:22:12]** you can import  
**[7:22:13]** use callback and use state from react  
**[7:22:18]** you can import use router  
**[7:22:21]** from not next slash router but next  
**[7:22:24]** slash navigation so make sure you don't  
**[7:22:26]** have that mistake let's import some  
**[7:22:28]** types so save  
**[7:22:30]** reservation  
**[7:22:32]** and save user from dot dot slash types  
**[7:22:35]** let's import heading from dot dot slash  
**[7:22:38]** component slash heading let's import  
**[7:22:40]** container from dot dot slash components  
**[7:22:43]** slash container and let's import listing  
**[7:22:45]** the card from  
**[7:22:48]** dot dot  
**[7:22:49]** slash components Slash listings slash  
**[7:22:53]** listing card like that great and now I'm  
**[7:22:57]** gonna go ahead and I'm just gonna  
**[7:23:00]** uh remove this div right here I'm going  
**[7:23:02]** to write container like that  
**[7:23:07]** container all right and inside that I'm  
**[7:23:10]** gonna add a heading  
**[7:23:12]** like this  
**[7:23:14]** oops  
**[7:23:16]** with a title of reservations and a  
**[7:23:19]** subtitle of bookings on your properties  
**[7:23:23]** like that so proper is like this great  
**[7:23:28]** and in order to see this let's go and  
**[7:23:31]** let's create a reservation right so we  
**[7:23:33]** are not looking at this empty state so  
**[7:23:35]** I'm going to go ahead again in Europe  
**[7:23:36]** Croatia here and I'm gonna book uh from  
**[7:23:40]** second to Fifth and click Reserve right  
**[7:23:42]** here that is going to redirect me uh to  
**[7:23:45]** slash trips but I'm gonna go to my  
**[7:23:47]** reservations here all right and now you  
**[7:23:50]** can see that we have a different view  
**[7:23:52]** here we have reservations booking on  
**[7:23:54]** your properties great and now before we  
**[7:23:56]** map over our reservations let's first  
**[7:23:59]** write the interface so the interface is  
**[7:24:02]** the following interface  
**[7:24:04]** presser  
**[7:24:05]** patients client props is equal to  
**[7:24:09]** reservations  
**[7:24:11]** safe reservation like that which is an  
**[7:24:14]** array and the current user is optional  
**[7:24:17]** say user quite null like this great now  
**[7:24:21]** let's just assign these props here so  
**[7:24:24]** reservation client props and I'm gonna  
**[7:24:26]** extract these values so reservations and  
**[7:24:29]** current user like that great now I'm  
**[7:24:33]** just going to write const router is  
**[7:24:34]** equal to use router here which we  
**[7:24:36]** imported from next slash navigation  
**[7:24:39]** const again deleting ID set deleting ID  
**[7:24:43]** is equal to use State and default value  
**[7:24:46]** of an empty string and we can reuse our  
**[7:24:49]** on cancel here so just write const on  
**[7:24:51]** cancel  
**[7:24:52]** is equal to use callback  
**[7:24:56]** just write an empty function here and  
**[7:24:59]** don't forget the dependency array so the  
**[7:25:01]** parameter we're going to take here is ID  
**[7:25:02]** which is a type of string and we're  
**[7:25:04]** going to say set deleting ID could be  
**[7:25:08]** this ID right here great and now let's  
**[7:25:10]** just write axis dot delete and open  
**[7:25:13]** template literals like that slash API  
**[7:25:16]** slash reservations  
**[7:25:18]** slash and open the ID like that right  
**[7:25:21]** dot then  
**[7:25:23]** inside of here we're going to write  
**[7:25:24]** toast.success  
**[7:25:27]** reservation canceled  
**[7:25:30]** and router.refresh like this  
**[7:25:34]** on catch  
**[7:25:35]** we're gonna write  
**[7:25:37]** post that error something went wrong  
**[7:25:40]** like that  
**[7:25:41]** and finally  
**[7:25:43]** we're going to remove the deleting ID so  
**[7:25:46]** set deleting ID it's just going to be an  
**[7:25:48]** empty string like that and in the  
**[7:25:50]** dependency rate don't forget to add  
**[7:25:52]** router your great great job okay and now  
**[7:25:56]** we can actually go here  
**[7:25:58]** and create another div inside of here  
**[7:26:00]** and let's give it a grid class name like  
**[7:26:02]** we did with the trips so class name  
**[7:26:05]** is going to be empty-10 grid grid Dash  
**[7:26:09]** call slash one SM grid Dash 4 and the  
**[7:26:13]** grid whoops MD grid Dash call slash  
**[7:26:17]** three LG grid Dash called slash 4 XL  
**[7:26:21]** grid Dash calls Dash five  
**[7:26:24]** do excel grid Dash course dash six so  
**[7:26:28]** just like that and gap-8 great and now  
**[7:26:31]** let's iterate over our reservations so  
**[7:26:34]** reservations.map  
**[7:26:36]** preservation  
**[7:26:38]** and immediately return the listing part  
**[7:26:40]** component which we also used in trips  
**[7:26:43]** let's give it a key of uh reservation  
**[7:26:46]** dot ID let's give it a data of  
**[7:26:49]** reservation dot listing  
**[7:26:52]** let's give it the reservation of  
**[7:26:54]** reservation like that  
**[7:26:57]** action ID to be  
**[7:27:00]** reservation dot ID  
**[7:27:03]** on action is going to be on cancel like  
**[7:27:06]** that  
**[7:27:08]** uh disabled it's going to be deleting ID  
**[7:27:12]** equal to reservation dot ID  
**[7:27:16]** and action label is going to be cancel  
**[7:27:19]** guest sorry to cancel guest  
**[7:27:23]** reservation like that and current euser  
**[7:27:26]** is going to be current user like that  
**[7:27:29]** perfect great and now if you wait a  
**[7:27:32]** second uh the reservations should appear  
**[7:27:36]** here maybe you can try and refresh yeah  
**[7:27:38]** we have it right here so right now  
**[7:27:41]** you're probably not seeing any  
**[7:27:43]** difference between this and between the  
**[7:27:45]** trips page so in order to see the  
**[7:27:47]** difference I'm going to show you uh how  
**[7:27:49]** to do that so uh instead of uh I'm going  
**[7:27:53]** to create another user here so I'm going  
**[7:27:55]** to log out here  
**[7:27:57]** just wait a second  
**[7:27:58]** and I'm going to create a new user which  
**[7:28:01]** is going to create a booking on one of  
**[7:28:04]** our properties so I'm gonna click sign  
**[7:28:05]** up here I'm going to create a user  
**[7:28:07]** called uh new  
**[7:28:10]** one.mail.com  
**[7:28:11]** new one and one two three three to one  
**[7:28:14]** as a password I'm going to click  
**[7:28:15]** continue  
**[7:28:18]** once our user creates  
**[7:28:21]** oh my bad so I have an error because I  
**[7:28:25]** did not refresh on time if this happens  
**[7:28:28]** yeah it's because the app folder is  
**[7:28:30]** still experimental so sometimes the page  
**[7:28:32]** completely breaks uh if you really want  
**[7:28:34]** to fix this without refreshing all the  
**[7:28:37]** time you can just shut down the  
**[7:28:38]** application like this and run npm run  
**[7:28:40]** Dev again perhaps this did not happen to  
**[7:28:42]** you at all so you can just continue  
**[7:28:43]** normally  
**[7:28:44]** all right so everything is fine now and  
**[7:28:46]** I'm just gonna try uh and sign up again  
**[7:28:48]** so I'm gonna write new one  
**[7:28:50]** mail.com new one and my password I'm  
**[7:28:55]** gonna click continue here  
**[7:28:58]** and let's just wait  
**[7:29:00]** uh okay and let's try login now so new  
**[7:29:03]** one mail.com  
**[7:29:07]** great and I am logged in great uh uh now  
**[7:29:11]** what I'm gonna do is I'm gonna go into  
**[7:29:14]** Europe Croatia for example here let's  
**[7:29:16]** just wait for a second so the listing  
**[7:29:18]** loads  
**[7:29:19]** all right and I'm going to create a  
**[7:29:21]** booking from 9th to 11th like that I'm  
**[7:29:24]** gonna click Reserve  
**[7:29:26]** and now we will be redirected to our  
**[7:29:29]** slash trips page let's just wait a  
**[7:29:31]** second for to compile great and so these  
**[7:29:33]** are my trips as the owner of reservation  
**[7:29:36]** but I'm not the owner of this listing so  
**[7:29:38]** if I go into my reservations here let's  
**[7:29:41]** just wait for it to compile what you're  
**[7:29:43]** going to see is that we Have No  
**[7:29:45]** Reservations found I only have trips but  
**[7:29:48]** I don't have reservations and what I can  
**[7:29:50]** do now I'm gonna log out again  
**[7:29:52]** and I'm gonna go  
**[7:29:54]** and log in as Antonio  
**[7:29:56]** so let's just wait a second  
**[7:29:58]** I'm going to log in as Antonio  
**[7:30:02]** mail.com whoops  
**[7:30:07]** I'm going to click continue here  
**[7:30:09]** all right I'm logged in and now if I go  
**[7:30:13]** into my reservations here  
**[7:30:15]** you can see that I have uh when we  
**[7:30:19]** selected from second to fifth I think  
**[7:30:21]** right so I can actually cancel guest  
**[7:30:24]** reservation here so I'm going to cancel  
**[7:30:25]** all of this here I'm going to cancel  
**[7:30:26]** this one  
**[7:30:28]** let's say for this refresh I'm also  
**[7:30:29]** going to cancel this one because I'm the  
**[7:30:31]** owner of this listings I'm going to log  
**[7:30:33]** out again now and I'm gonna go back uh  
**[7:30:36]** into the new user so you can see that  
**[7:30:38]** their reservation has been canceled  
**[7:30:40]** because I as the owner have canceled it  
**[7:30:43]** so I'm gonna write new one mail.com one  
**[7:30:46]** two three three two one and click  
**[7:30:47]** continue  
**[7:30:48]** and if I go into my trips  
**[7:30:51]** you can see that I have no trips because  
**[7:30:53]** the owner of the listing which is  
**[7:30:55]** Antonio in this case has removed my trip  
**[7:30:58]** amazing amazing job and just before we  
**[7:31:00]** wrap this up I noticed something so I  
**[7:31:03]** want to log out here  
**[7:31:06]** I'm just gonna refresh everything on  
**[7:31:08]** localhost  
**[7:31:10]** yeah and one thing I noticed is that  
**[7:31:12]** when we sign up uh the login model did  
**[7:31:15]** not appear and I want that to happen so  
**[7:31:17]** uh let's just close everything and go  
**[7:31:19]** into app into components into models  
**[7:31:22]** into register model right here  
**[7:31:25]** and let's find this action yeah so once  
**[7:31:29]** we successfully do the axes that post  
**[7:31:31]** API register let's also just add  
**[7:31:35]** um login model dot on open like that  
**[7:31:38]** just below this so after we successfully  
**[7:31:41]** register close the register model and  
**[7:31:43]** open the login model that's going to be  
**[7:31:45]** a much better experience for the user  
**[7:31:47]** right so I'm going to try that now I'm  
**[7:31:49]** going to refresh everything  
**[7:31:51]** let's just wait a second so it compiles  
**[7:31:55]** all right and I'm going to try and  
**[7:31:56]** create a new user so I'm going to write  
**[7:31:58]** new three mail.com new three and I'm  
**[7:32:03]** going to click continue  
**[7:32:05]** and great so after it has been success I  
**[7:32:08]** can actually log in again but before we  
**[7:32:10]** do that let's also add a success message  
**[7:32:12]** here so post that success  
**[7:32:14]** let's say um let's just find success  
**[7:32:17]** like that  
**[7:32:19]** great so I'm gonna go back to create my  
**[7:32:21]** account and I'm gonna register with new  
**[7:32:23]** four and new four here  
**[7:32:27]** click continue great so now I have the  
**[7:32:29]** success message and redirected here and  
**[7:32:31]** I can try a new core  
**[7:32:34]** and continue logging in  
**[7:32:36]** great and I am now logged in as new for  
**[7:32:40]** amazing amazing job so just to recap  
**[7:32:43]** what we did we fixed the login model uh  
**[7:32:45]** problem well it's not exactly a problem  
**[7:32:47]** but a better user experience and we  
**[7:32:49]** finished the my reservations and my  
**[7:32:52]** trips so we can now create trips we can  
**[7:32:54]** create reservations we can create  
**[7:32:55]** bookings and we can also cancel them uh  
**[7:32:59]** all that's left now is to create my  
**[7:33:01]** reservations my properties and last  
**[7:33:04]** thing we're gonna uh create a model uh  
**[7:33:08]** to enable all of these filters in this  
**[7:33:10]** main search right here amazing amazing  
**[7:33:12]** job  
**[7:33:13]** all right so now we have this slash  
**[7:33:16]** favorites route that here that is not  
**[7:33:18]** used but we have all the functionality  
**[7:33:20]** needed for the favorites so first things  
**[7:33:23]** first I'm gonna close everything here  
**[7:33:25]** and I'm gonna go into app into  
**[7:33:27]** components into navbar user menu and  
**[7:33:31]** just the way we did with reservations  
**[7:33:33]** I'm gonna add four favorites here so I'm  
**[7:33:35]** gonna write router.push  
**[7:33:37]** slash favorites just like that okay and  
**[7:33:42]** now let's create the page for the  
**[7:33:44]** favorites so go into app and create a  
**[7:33:46]** new folder called favorites like that  
**[7:33:49]** and inside of that create a new file  
**[7:33:52]** page.dsx great and you can import empty  
**[7:33:56]** state from components empty State and  
**[7:33:59]** you can import client only from  
**[7:34:01]** components to client only you can import  
**[7:34:04]** get  
**[7:34:05]** current user from actions get current  
**[7:34:07]** user and you can import uh get favorite  
**[7:34:10]** listings which actually we don't have  
**[7:34:12]** yet so uh before we do that let's just  
**[7:34:15]** finish writing this silicon's listing  
**[7:34:17]** page is an asynchronous function  
**[7:34:21]** which for now it's just going to return  
**[7:34:23]** a client only like this  
**[7:34:27]** and I'm just going to write empty state  
**[7:34:31]** and let's give it a title of no  
**[7:34:34]** favorites  
**[7:34:36]** found and the subtitle of  
**[7:34:39]** looks like you have no favorite listings  
**[7:34:43]** like that and make sure you export  
**[7:34:45]** default listing page at the bottom uh  
**[7:34:49]** right here okay and now you can try and  
**[7:34:52]** click on my favorites here and after it  
**[7:34:54]** compiles you should be able to see uh  
**[7:34:57]** Slash favorites with our empty States  
**[7:34:59]** like that so just make sure you're at  
**[7:35:01]** localhost 3000 at sorry slash favorites  
**[7:35:04]** like that okay and now let's go into our  
**[7:35:07]** actions let's go into actions and click  
**[7:35:09]** new file and create get favorite  
**[7:35:12]** listings plot TS like that and I'm gonna  
**[7:35:16]** import Prisma from add slash app slash  
**[7:35:19]** Libs Prisma BB like that and I'm gonna  
**[7:35:23]** import uh get current user from dot  
**[7:35:27]** slash get current user because we are in  
**[7:35:29]** the actions folder so we can access it  
**[7:35:31]** very easily great and now just write  
**[7:35:33]** export default async function get  
**[7:35:37]** favorite listings  
**[7:35:40]** and open a try and catch block and in  
**[7:35:42]** the try block write cons current user is  
**[7:35:45]** equal to a weight we get current user  
**[7:35:48]** like that and just write if there is no  
**[7:35:50]** current user  
**[7:35:52]** just return an empty array because there  
**[7:35:55]** are no favorite listings to load and now  
**[7:35:57]** let's find our favorites so for that  
**[7:35:59]** we're gonna write const favorites are  
**[7:36:01]** equal to await Prisma dot listing dot  
**[7:36:04]** find many  
**[7:36:06]** where  
**[7:36:08]** ID open an object and write in open an  
**[7:36:12]** array and you're gonna spread  
**[7:36:14]** parenthesis current user dot favorite  
**[7:36:18]** IDs pipe pipe empty array like that  
**[7:36:21]** great and uh what we have to do now of  
**[7:36:25]** course is sanitize our favorites so just  
**[7:36:28]** write const save favorites is equal to  
**[7:36:31]** favorites.map  
**[7:36:34]** favorite  
**[7:36:35]** and just return an immediate object so  
**[7:36:38]** you can spread favorite inside of that  
**[7:36:40]** and just fix the created ads to be  
**[7:36:43]** favorite dot created at let's do ISO  
**[7:36:46]** string just like that and then feel safe  
**[7:36:49]** to just return saved favorites like that  
**[7:36:52]** and in the catch block give it a type of  
**[7:36:56]** any and just write throw new error error  
**[7:37:01]** like that and just make sure you  
**[7:37:04]** actually  
**[7:37:05]** don't misspell this so just return this  
**[7:37:07]** save favorites from here great  
**[7:37:12]** and now you can go back in a page.tsx  
**[7:37:15]** here and you can actually import  
**[7:37:18]** yet favorites like this from dot dot  
**[7:37:22]** slash action slash get favorite listings  
**[7:37:24]** uh great great job  
**[7:37:27]** okay and now I'm gonna load my listings  
**[7:37:30]** here so I'm gonna write const listings  
**[7:37:32]** equal await  
**[7:37:36]** get favorite listings const current user  
**[7:37:40]** await to get current user like that and  
**[7:37:44]** first things first instead of just  
**[7:37:46]** returning this I'm gonna write if  
**[7:37:47]** listings length is equal to zero uh in  
**[7:37:51]** that case we're gonna return this which  
**[7:37:53]** we created right here so just in them  
**[7:37:55]** that a little bit great and otherwise  
**[7:37:58]** we're gonna return a client only  
**[7:38:03]** like this and inside of that write  
**[7:38:06]** favorites client like that and favorites  
**[7:38:10]** client is gonna have listings  
**[7:38:13]** and current  
**[7:38:15]** user  
**[7:38:17]** like that great and you can save this uh  
**[7:38:21]** and if we had any favorites we would  
**[7:38:23]** have gotten an error so let's just go  
**[7:38:24]** and make sure you favorite something  
**[7:38:26]** because you need to get an error here so  
**[7:38:27]** I'm going to click save here sorry I'm  
**[7:38:29]** going to click like here so it becomes  
**[7:38:31]** uh my favorite okay let's just wait for  
**[7:38:34]** this to reload this is not an error this  
**[7:38:37]** just happens with next 13 app router  
**[7:38:39]** okay uh and now that this is loaded  
**[7:38:42]** let's just go into my favorites here so  
**[7:38:45]** it loads localhost at 3000 uh Slash  
**[7:38:48]** favorites and we get an error favorites  
**[7:38:50]** client is not defined great so let's  
**[7:38:53]** just go into favorites where we have our  
**[7:38:56]** page.dsx and let's just create a new  
**[7:38:59]** file whoops new file favorites client  
**[7:39:04]** that the SX like that and I'm just going  
**[7:39:07]** to go ahead and fix this error so  
**[7:39:09]** favorites client and I'm just going to  
**[7:39:12]** write a div  
**[7:39:14]** like this and now I'm gonna go back into  
**[7:39:17]** page.dsx and I'm just going to import  
**[7:39:19]** this from dot slash favorites client  
**[7:39:22]** like that and I'm Gonna Save this and  
**[7:39:24]** now we're gonna get rid of this error uh  
**[7:39:26]** once the page compiles great and we have  
**[7:39:30]** our favorites client text right here so  
**[7:39:33]** let's go back into our favorites client  
**[7:39:35]** here  
**[7:39:36]** uh and let's uh actually uh let's add an  
**[7:39:40]** interface for this first so interface  
**[7:39:44]** favorites client  
**[7:39:47]** props is going to accept listings which  
**[7:39:49]** is an array of safe listing which you  
**[7:39:52]** can import from dot dot slash types so  
**[7:39:54]** make sure you put this little array at  
**[7:39:55]** the end and of course you have current  
**[7:39:58]** user a question mark saved user which  
**[7:40:01]** can also import whoops which can also  
**[7:40:03]** import from data slash types and just  
**[7:40:05]** add a note here great and now let's add  
**[7:40:08]** these props here so react.fc favorites  
**[7:40:11]** client props  
**[7:40:13]** we're gonna have listings and current  
**[7:40:15]** user in the props right here instead of  
**[7:40:18]** this div let's just return a container  
**[7:40:20]** which you can import from components  
**[7:40:22]** container  
**[7:40:24]** great inside of that let's add a heading  
**[7:40:28]** which can also import from components  
**[7:40:30]** heading right here great  
**[7:40:33]** and let's give this a title of favorites  
**[7:40:36]** and a subtitle of list of places you  
**[7:40:41]** have favorited like that  
**[7:40:45]** great so now instead of this favorites  
**[7:40:47]** client we should get that header great  
**[7:40:50]** it's right here and now let's just write  
**[7:40:52]** our grid here as usual so class name  
**[7:40:58]** it's gonna have a neat empty 10 grid  
**[7:41:01]** grid Dash coals-1 SM grid Dash called  
**[7:41:04]** slash two  
**[7:41:06]** MD grid Dash calls Dash three LG  
**[7:41:12]** grid Dash called slash or Excel grid  
**[7:41:15]** Dash holes Dash five and two Excel grid  
**[7:41:20]** Dash calls dash six you can also copy  
**[7:41:22]** and paste this from uh either trips or  
**[7:41:25]** reservations and GAP Dash 8 like that  
**[7:41:28]** and we can safely now either it over  
**[7:41:30]** this so just write listings.map listing  
**[7:41:34]** like this  
**[7:41:35]** and immediately return a listing record  
**[7:41:37]** which uh whoops  
**[7:41:40]** listing card like this which you can  
**[7:41:43]** import from dot slash dot slash  
**[7:41:45]** component slash listing slash listing  
**[7:41:47]** card  
**[7:41:49]** and just give it a current user  
**[7:41:54]** give it a key of listing.id and give it  
**[7:41:58]** a data of listing uh like that great and  
**[7:42:02]** now if we wait a second we should see  
**[7:42:05]** our new yeah there we go and if I go  
**[7:42:09]** ahead and go into uh and favorite Sweden  
**[7:42:12]** for example  
**[7:42:13]** await a second that it triggers the API  
**[7:42:15]** call  
**[7:42:17]** all right so it's success and it's going  
**[7:42:20]** to refresh great and if I go into my  
**[7:42:22]** favorites uh again now it's gonna load  
**[7:42:25]** new favorites like that and I can remove  
**[7:42:27]** them from the favorites as well  
**[7:42:30]** great that's it we finished our  
**[7:42:33]** favorites uh great great job  
**[7:42:36]** all right and now let's create the last  
**[7:42:39]** page in this navigation bar my  
**[7:42:42]** properties so let's close everything up  
**[7:42:45]** and let's go into app components navbar  
**[7:42:48]** user menu here and instead of an empty  
**[7:42:51]** array here sorry an empty function just  
**[7:42:53]** write router that push  
**[7:42:55]** slash properties like that great  
**[7:43:00]** and now in order to start working on  
**[7:43:02]** properties we have to go and head into  
**[7:43:05]** our get listings action which we already  
**[7:43:08]** use to fetch all listings on the main  
**[7:43:11]** page and I'm gonna go ahead and create  
**[7:43:13]** an export interface I listings  
**[7:43:18]** params like that and I'm going to write  
**[7:43:20]** user ID question mark string like that  
**[7:43:23]** and in here I'm gonna accept those  
**[7:43:26]** parents like that and right eye listings  
**[7:43:28]** params just like that great and now  
**[7:43:31]** instead of just fetching all of the  
**[7:43:33]** listings we're gonna get add an option  
**[7:43:35]** here uh so first things first I'm going  
**[7:43:38]** to extract user ID from params like that  
**[7:43:42]** and then I'm gonna write let query any  
**[7:43:45]** is equal to an object like that make  
**[7:43:49]** sure you write let and not cones because  
**[7:43:51]** later we're gonna need this for  
**[7:43:53]** something else but for now you can just  
**[7:43:55]** use an if Clause if there is a user ID  
**[7:43:58]** just write query dot user ID is equal to  
**[7:44:01]** user ID like that and make sure your if  
**[7:44:04]** Clause checks for uh user ID just like  
**[7:44:08]** this and now instead of just having this  
**[7:44:10]** order by we're also going to have where  
**[7:44:12]** query uh just like that and everything  
**[7:44:15]** else can stay exactly the same and just  
**[7:44:17]** test on your or a slash page if  
**[7:44:20]** everything is okay so okay we have an  
**[7:44:21]** error here let's just check that all  
**[7:44:24]** right so what I want you to do is close  
**[7:44:26]** everything and go back into app  
**[7:44:29]** page.dsx here where we actually use this  
**[7:44:31]** get listings you can see we have an  
**[7:44:33]** error here so what I want you to do is I  
**[7:44:36]** want you to create an interface on props  
**[7:44:40]** like that and write search params  
**[7:44:43]** which are going to be I listing params  
**[7:44:46]** which we just created in this action get  
**[7:44:48]** listings so this thing we exported right  
**[7:44:51]** here make sure you export it so in this  
**[7:44:53]** actions get listings make sure you have  
**[7:44:56]** interface eye listing params and you  
**[7:44:58]** export it from that component so we can  
**[7:45:00]** import it here by the structuring like  
**[7:45:03]** this so we imported I listing terms from  
**[7:45:05]** dot slash actions get listings alongside  
**[7:45:07]** our get listings function like that  
**[7:45:09]** great and now inside of here I'm  
**[7:45:13]** actually going to change this a bit so  
**[7:45:14]** I'm going to write constant home is  
**[7:45:17]** equal to async function like this and  
**[7:45:20]** just remember to go to the bottom and  
**[7:45:22]** write export people home like that great  
**[7:45:25]** and now inside of that what I'm going to  
**[7:45:28]** write  
**[7:45:29]** is search programs  
**[7:45:31]** home props like that great and now I can  
**[7:45:34]** use these search params to pass it as an  
**[7:45:37]** object here great and now if you go  
**[7:45:40]** ahead and refresh  
**[7:45:42]** the error should go away  
**[7:45:45]** um because search params in server  
**[7:45:47]** component is always an object regardless  
**[7:45:50]** if there is nothing in the URL for now  
**[7:45:51]** but this is already a sneak peek in how  
**[7:45:54]** we are going to use these filters to  
**[7:45:56]** actually filter by category here great  
**[7:45:59]** great job  
**[7:46:00]** okay uh and now what I want you to do is  
**[7:46:03]** I want you to close everything  
**[7:46:05]** and I want you to copy uh sorry go into  
**[7:46:09]** app folder and you can just copy trips  
**[7:46:12]** for example so just go ahead and copy  
**[7:46:13]** trips and paste it in the app folder and  
**[7:46:16]** rename it to properties so we don't have  
**[7:46:19]** to write everything that's going to be  
**[7:46:20]** very similar here so go into page right  
**[7:46:23]** here and first thing I want you to do is  
**[7:46:25]** to rename the strips page to properties  
**[7:46:29]** page like that great great job all right  
**[7:46:32]** so first we're going to fetch our  
**[7:46:34]** current user as always  
**[7:46:36]** unauthorized can stay exactly the same  
**[7:46:38]** now instead of reservations we're going  
**[7:46:40]** to call listings and instead of get  
**[7:46:42]** reservations we're going to use get  
**[7:46:44]** listings actions  
**[7:46:47]** so import get listings from dot dot  
**[7:46:49]** slash actions get listings and you can  
**[7:46:51]** remove get reservations here great  
**[7:46:54]** now the user ID will stay exactly the  
**[7:46:56]** same we just added that in the function  
**[7:46:58]** instead of reservations.length zero is  
**[7:47:01]** going to be listings.length and the  
**[7:47:02]** title is going to be you know properties  
**[7:47:05]** no properties found and we're going to  
**[7:47:07]** write the subtitle of looks like you uh  
**[7:47:11]** I have no properties like that great and  
**[7:47:15]** now instead of trips client we're  
**[7:47:17]** actually going to use a page we're going  
**[7:47:20]** to use properties client here so just go  
**[7:47:22]** ahead and rename the strips client to  
**[7:47:24]** properties client like that  
**[7:47:29]** go back into page.dsx and just rename  
**[7:47:33]** this to properties client  
**[7:47:35]** and the import is dot slash properties  
**[7:47:38]** client as well and instead of trips  
**[7:47:40]** client just use properties client like  
**[7:47:43]** that and properties client instead of  
**[7:47:45]** reservations it's gonna accept listings  
**[7:47:47]** and just pass in the listings here as  
**[7:47:50]** well so go ahead and paste it like this  
**[7:47:52]** great now let's go back into properties  
**[7:47:55]** into properties client component and  
**[7:47:57]** first let's just rename both the types  
**[7:48:00]** and the component so I'm going to do  
**[7:48:01]** that using this and just write  
**[7:48:03]** properties client like that great and  
**[7:48:07]** inside properties client I'm going to  
**[7:48:08]** replace reservations with listings and  
**[7:48:11]** instead of safe reservation is going to  
**[7:48:12]** be say listing from types like this and  
**[7:48:16]** you can remove safe reservation I'm not  
**[7:48:18]** going to use that now we get an  
**[7:48:20]** underline here because we're using  
**[7:48:21]** reservations so just make sure you use  
**[7:48:23]** listings well just like that  
**[7:48:26]** now on cancel is going to be pretty  
**[7:48:28]** similar actually so we can leave this  
**[7:48:30]** exactly the same except uh the route  
**[7:48:32]** slash API slash reservations we're  
**[7:48:34]** actually going to be able to delete our  
**[7:48:36]** properties so the route is going to be  
**[7:48:37]** slash API Slash listings uh and this ID  
**[7:48:41]** right here and instead of reservation  
**[7:48:43]** cancel we're going to say listing  
**[7:48:45]** deleted like that great great job all  
**[7:48:48]** right and now in this heading right here  
**[7:48:51]** instead of title trips it's going to be  
**[7:48:52]** titled properties like that and the  
**[7:48:55]** subtitle is going to be list  
**[7:48:58]** of your properties just like that great  
**[7:49:01]** and you can go ahead and try and go into  
**[7:49:04]** my properties here so you actually see  
**[7:49:06]** what we're doing and I'm pretty sure  
**[7:49:07]** we're going to get an error uh actually  
**[7:49:10]** we're not yes because we are in a  
**[7:49:12]** different account here so  
**[7:49:14]** uh let's just fix this error quickly so  
**[7:49:16]** instead of iterating over reservations  
**[7:49:19]** here let's actually use listings like  
**[7:49:22]** that so listings.map and instead of  
**[7:49:24]** reservation is going to be listing like  
**[7:49:26]** that so it's going to have a listing.id  
**[7:49:29]** data is going to be the entire listing  
**[7:49:31]** like that reservation is not needed in  
**[7:49:34]** this case the action ID is going to be  
**[7:49:36]** uh listing dot ID on cancel is going to  
**[7:49:39]** be uncancel and disable is going to be  
**[7:49:41]** deleting ID is equal to listing.id and  
**[7:49:44]** instead of cancel reservation is going  
**[7:49:46]** to be read property just like that great  
**[7:49:51]** the reason I'm not seeing any properties  
**[7:49:53]** is because I'm in the user that has no  
**[7:49:55]** properties so I can either create one or  
**[7:49:57]** I think it's much simpler that I log out  
**[7:49:58]** and log in into a user which has some  
**[7:50:01]** properties  
**[7:50:03]** all right so I'm going to click login  
**[7:50:05]** here and I'm going to go into Antonio  
**[7:50:06]** mail.com  
**[7:50:08]** and login  
**[7:50:10]** great and you can see I have a list of  
**[7:50:13]** my properties right here amazing and now  
**[7:50:16]** I have to create a route for this delete  
**[7:50:18]** properties because if I click now we're  
**[7:50:20]** gonna get an error because this slash  
**[7:50:22]** API Slash listings ID does not exist so  
**[7:50:26]** let's go into our app API folder into  
**[7:50:29]** listings right here and create a new  
**[7:50:31]** folder square brackets listing ID and  
**[7:50:34]** inside of there create a new file  
**[7:50:36]** route.ds great go ahead and import  
**[7:50:41]** next response from next server like that  
**[7:50:45]** import get current user from add slash  
**[7:50:48]** app actions get current user and import  
**[7:50:50]** Prisma from add slash app slash lit  
**[7:50:54]** slash Prisma DB like that great let's  
**[7:50:57]** create an interface I parents with a  
**[7:51:00]** listing ID question mark whoops  
**[7:51:04]** string just like that and write export  
**[7:51:07]** async function delete make sure you  
**[7:51:10]** didn't accidentally write export default  
**[7:51:12]** open this function inside and write  
**[7:51:14]** request request  
**[7:51:17]** and the structure params here  
**[7:51:21]** and just map it to params by params like  
**[7:51:25]** that and I'm just going to remove the  
**[7:51:26]** space here so it's more semantically  
**[7:51:29]** correct all right now I'm gonna get the  
**[7:51:31]** current user so const current user is  
**[7:51:33]** equal to await get current user like  
**[7:51:36]** that  
**[7:51:37]** if there is no current user and it's  
**[7:51:39]** trying to delete the property we're  
**[7:51:41]** gonna write return  
**[7:51:42]** nextresponse dot error like that now  
**[7:51:46]** let's extract the listing ID from the  
**[7:51:48]** parents  
**[7:51:49]** and let's actually check if the listing  
**[7:51:51]** ID is correct so if there is no listing  
**[7:51:54]** ID or if typo listing ID is not equal to  
**[7:51:58]** string we're going to throw new error  
**[7:52:02]** invalid ID like that great and now all  
**[7:52:06]** I'm gonna do is const the listing is  
**[7:52:08]** equal to 08  
**[7:52:09]** prisma.listing dot Elite many  
**[7:52:13]** and doing that right where ID is equal  
**[7:52:16]** to listing ID and user ID is equal to  
**[7:52:19]** current user.id so the reason I'm using  
**[7:52:22]** delete many and not delete one uh is  
**[7:52:24]** because we cannot pass this user ID we  
**[7:52:26]** cannot query by multiple aware inside  
**[7:52:28]** the lead menu and I only want the  
**[7:52:30]** current user who is also the owner of  
**[7:52:32]** the listing which we can check by  
**[7:52:34]** comparing with user ID to be able to  
**[7:52:36]** delete this listing great and you can  
**[7:52:38]** just go ahead and write return next  
**[7:52:41]** response.json listing like that great  
**[7:52:45]** and now we have the working route so  
**[7:52:48]** this slash API Slash listings slash ID  
**[7:52:51]** should actually work just fine I'm going  
**[7:52:53]** to refresh my page just to ensure that  
**[7:52:55]** there are no errors ready to happen  
**[7:52:57]** great and I'm gonna go ahead and try and  
**[7:53:00]** delete this Europe Sweden property here  
**[7:53:02]** so I'm gonna click delete property and  
**[7:53:04]** we get a success listing deleted and  
**[7:53:07]** it's no longer here and if I go into my  
**[7:53:09]** index page to try and see uh I can only  
**[7:53:12]** see the creation one great great job we  
**[7:53:15]** successfully finished all of the sidebar  
**[7:53:17]** items the only things left now uh is to  
**[7:53:20]** connect these category filters and  
**[7:53:23]** create a model for this search uh  
**[7:53:26]** filters right here and it's not going to  
**[7:53:28]** take too much time because we created  
**[7:53:30]** majority of those components using this  
**[7:53:32]** rent model here and we're also going to  
**[7:53:34]** add some loading States we're going to  
**[7:53:36]** deploy it to versal and that is going to  
**[7:53:38]** be it great job  
**[7:53:39]** all right so now we're going to create  
**[7:53:42]** the actual search model here so I'm  
**[7:53:44]** going to close everything and let's go  
**[7:53:46]** into Hooks and let's just copy uh use a  
**[7:53:49]** login model and paste it and rename it  
**[7:53:52]** to use search model like that  
**[7:53:56]** let's rename all instances of login  
**[7:53:58]** model into search model like that so  
**[7:54:01]** we're going to have a search model store  
**[7:54:03]** use a search model and Export default  
**[7:54:05]** very important to use a search model  
**[7:54:07]** great now that we have that we can go  
**[7:54:11]** into app into components into navbar  
**[7:54:14]** search right here  
**[7:54:17]** and what we're actually going to write  
**[7:54:19]** is we're going to use our search model  
**[7:54:21]** so cons search model  
**[7:54:24]** is equal to use search model like that  
**[7:54:27]** and you can import that from ad slash  
**[7:54:28]** apps hooks use search model great and  
**[7:54:32]** now what we're actually going to write  
**[7:54:33]** on this main div right here I'm going to  
**[7:54:35]** add on click  
**[7:54:37]** search model dot on open like that  
**[7:54:39]** whoops so just on open do not execute it  
**[7:54:41]** so just search model dot on open like  
**[7:54:44]** that if you click nothing's gonna happen  
**[7:54:45]** now so you don't have to click now and  
**[7:54:48]** what I'm going to create next is I'm  
**[7:54:49]** going to go into app into components  
**[7:54:51]** into models and I'm going to create a  
**[7:54:53]** new file search model that's the SX like  
**[7:54:57]** that  
**[7:54:58]** I'm gonna name it uh search model like  
**[7:55:02]** that and what I'm going to do now I'm  
**[7:55:04]** going to return a model component which  
**[7:55:06]** you can import from dot slash model  
**[7:55:08]** because we are in the models folder and  
**[7:55:10]** we have the model right here great and  
**[7:55:13]** I'm just going to add const search model  
**[7:55:16]** is equal to use search model like that  
**[7:55:19]** you can import that from add app hooks  
**[7:55:21]** use search model like that and I'm going  
**[7:55:25]** to add a couple of controls here so is  
**[7:55:27]** open it's going to be controlled by  
**[7:55:28]** search model that is open on close it's  
**[7:55:32]** going to be search model dot on close  
**[7:55:38]** on submit is going to be search model  
**[7:55:40]** dot on open  
**[7:55:42]** title uh is going to be let's see what  
**[7:55:46]** the title should be  
**[7:55:48]** so the title should be filters  
**[7:55:52]** the action label is going to be submit  
**[7:55:56]** or let's say search yeah like that great  
**[7:56:00]** okay and now that we have this search  
**[7:56:02]** model let's go into  
**[7:56:04]** our app folder right here let's go into  
**[7:56:08]** layout.the SX and the same way we added  
**[7:56:10]** rent model let's just import search  
**[7:56:12]** model like that from dot slash  
**[7:56:15]** components models search model let's  
**[7:56:17]** place them along here with all the other  
**[7:56:18]** components great and now if you try and  
**[7:56:21]** click on this uh make sure you refresh  
**[7:56:23]** before that  
**[7:56:25]** so just make sure the page compiles  
**[7:56:28]** great and we get an error here and that  
**[7:56:30]** is because I have not marked the uh  
**[7:56:33]** components models  
**[7:56:35]** search model as use client so make sure  
**[7:56:37]** you add use client at the top right here  
**[7:56:41]** I'm Gonna Save and refresh again to see  
**[7:56:45]** if the error went away  
**[7:56:46]** great the error goes away and let me try  
**[7:56:48]** and click here and great so now our  
**[7:56:51]** search filters actually open the filters  
**[7:56:54]** model great now let's actually go ahead  
**[7:56:57]** and let's write some functions for this  
**[7:56:59]** model so I'm going to write honest  
**[7:57:01]** router is equal to use router which you  
**[7:57:03]** can import from next slash navigation  
**[7:57:05]** like that we're also going to use search  
**[7:57:07]** we're going to use params as well so go  
**[7:57:09]** ahead and write const terms are equal  
**[7:57:11]** use search  
**[7:57:13]** params like that also from next slash  
**[7:57:17]** navigation  
**[7:57:18]** uh great now let's add the current step  
**[7:57:21]** so cons step  
**[7:57:24]** step  
**[7:57:27]** is equal to use state  
**[7:57:29]** which you can import from react and the  
**[7:57:31]** default is going to be one of our enums  
**[7:57:34]** so let's go ahead I'm just gonna order  
**[7:57:36]** this a little bit  
**[7:57:38]** like that let's write our enums here so  
**[7:57:41]** I know sorry Adam  
**[7:57:44]** steps we're gonna have three steps so  
**[7:57:47]** location is zero  
**[7:57:49]** date is one and info is two so those are  
**[7:57:53]** all the steps we're gonna have and the  
**[7:57:55]** first step is going to be steps dot  
**[7:57:57]** location just like that great now I'm  
**[7:58:00]** gonna add a state for our guest count so  
**[7:58:02]** const guest count set  
**[7:58:05]** yes account is equal to use State and by  
**[7:58:09]** default it's going to be one and I'm  
**[7:58:12]** gonna do the same for room count so set  
**[7:58:15]** room count and the same for bathroom  
**[7:58:19]** count and set bathroom count like that  
**[7:58:23]** great and we're also going to create a  
**[7:58:25]** state for date range so const the range  
**[7:58:28]** set date range is going to be used state  
**[7:58:33]** and in pointy brackets make sure you add  
**[7:58:35]** range which you can import from react  
**[7:58:38]** date range right here so just the  
**[7:58:40]** structure range like that and just add  
**[7:58:42]** that to the top as well great and the  
**[7:58:44]** default value of this state is going to  
**[7:58:46]** be start date  
**[7:58:47]** new date  
**[7:58:49]** and date new date  
**[7:58:52]** and T is going to be selection like that  
**[7:58:55]** correct okay and now let's go ahead and  
**[7:58:59]** let's import our map so const map is  
**[7:59:01]** going to be going to use memo  
**[7:59:07]** is your memo and now it's going to  
**[7:59:09]** return dynamic  
**[7:59:12]** which you can import from next slash  
**[7:59:13]** Dynamic and dynamic is going to import  
**[7:59:16]** uh import  
**[7:59:19]** dot dot slash map like that  
**[7:59:22]** and I'm gonna pass in SSR post here and  
**[7:59:25]** just don't forget to add the dependency  
**[7:59:27]** array location like that at the end  
**[7:59:30]** great so we already did this in one of  
**[7:59:33]** the other components so basically we're  
**[7:59:35]** going to import map using use memo which  
**[7:59:38]** returns Dynamic which returns an import  
**[7:59:40]** of map and immediately we pass an object  
**[7:59:42]** to turn off server-side rendering for  
**[7:59:44]** that and we're going to re-render map  
**[7:59:45]** every time we change our location uh  
**[7:59:48]** great  
**[7:59:50]** and right now  
**[7:59:53]** and one mistake we made this location  
**[7:59:55]** doesn't actually exist here right now so  
**[7:59:57]** just go ahead and write const location  
**[7:59:59]** [Music]  
**[8:00:01]** set location use  
**[8:00:04]** state  
**[8:00:06]** and now we have our location and just  
**[8:00:09]** give it a pointy brackets here type of  
**[8:00:11]** country select value which you can  
**[8:00:13]** import from DOTA slash input slash  
**[8:00:16]** country select right here if you cannot  
**[8:00:19]** import it just make sure that you have  
**[8:00:20]** this export type country select value in  
**[8:00:23]** your components inputs country select  
**[8:00:24]** right here we're going to use that in  
**[8:00:26]** this search model okay great now that we  
**[8:00:30]** have our map  
**[8:00:32]** let's create our own back and on next  
**[8:00:35]** and on submit values so I'm going to go  
**[8:00:37]** ahead and write const on back use  
**[8:00:40]** callback which you can import from react  
**[8:00:45]** what that is going to do is it's going  
**[8:00:46]** to say set step  
**[8:00:49]** and it's going to turn the current step  
**[8:00:50]** and just give it a value minus one so  
**[8:00:53]** we're just going to reduce what  
**[8:00:54]** currently exists const on next is going  
**[8:00:56]** to be the opposite of that so use  
**[8:00:58]** callback  
**[8:01:01]** add the dependency array and just write  
**[8:01:03]** set step value  
**[8:01:06]** Value Plus one like that we already did  
**[8:01:09]** this in the rent model but this is going  
**[8:01:10]** to be a much simpler one than the rent  
**[8:01:12]** model great and now we're going to write  
**[8:01:14]** our uh on submit function here so go  
**[8:01:17]** ahead and write const on submit is equal  
**[8:01:19]** to use all that  
**[8:01:24]** like this and just expand this function  
**[8:01:27]** here and make sure the function inside  
**[8:01:29]** callback is asynchronous  
**[8:01:32]** synchronous like this great first things  
**[8:01:35]** first we're going to check if we are on  
**[8:01:36]** the last step so if step is not equal to  
**[8:01:40]** steps dot info so if we are not on the  
**[8:01:42]** last step in that case we're just going  
**[8:01:44]** to return on next right back great  
**[8:01:47]** otherwise we're going to define the  
**[8:01:49]** current query select current query  
**[8:01:53]** query is equal to an empty array like  
**[8:01:55]** that  
**[8:01:57]** if there are any parents where do we get  
**[8:02:00]** the params from well from eu's search  
**[8:02:03]** params right here so if we have any  
**[8:02:05]** terms  
**[8:02:06]** we're going to use current  
**[8:02:07]** query  
**[8:02:09]** and now we're going to parse those  
**[8:02:11]** parameters so for that I'm going to  
**[8:02:13]** import Qs  
**[8:02:14]** and just go to the top right here and  
**[8:02:16]** import us from query Dash string like  
**[8:02:19]** that great  
**[8:02:21]** go back into your unsubmit function and  
**[8:02:23]** just write Qs dot uh Parts arms to  
**[8:02:28]** string like that great and now just  
**[8:02:32]** write const updated query  
**[8:02:35]** give it a type of any  
**[8:02:37]** and inside of that you're going to  
**[8:02:39]** spread the current query so everything  
**[8:02:41]** that currently exists which could be the  
**[8:02:43]** category for example you're going to  
**[8:02:45]** spread the current query and you're just  
**[8:02:46]** going to write location value equation  
**[8:02:49]** question mark dot value like that you're  
**[8:02:52]** going to write a guest count room count  
**[8:02:55]** oops  
**[8:02:57]** discount room count  
**[8:03:00]** bathroom count  
**[8:03:02]** like that and that's going to be our  
**[8:03:04]** initial updated query and now we're  
**[8:03:06]** going to check whether we added and date  
**[8:03:08]** ranges so we're going to write if date  
**[8:03:10]** range dot start date in that case we're  
**[8:03:13]** going to write updated query dot start  
**[8:03:16]** date is equal to format ISO which you  
**[8:03:20]** can import from date Dash FNS so just  
**[8:03:22]** make sure you import format ISO from  
**[8:03:24]** date Dash app and S I'm going to put it  
**[8:03:26]** here to the top go back into your uh on  
**[8:03:29]** submit function here  
**[8:03:30]** all right so we're going to format ISO  
**[8:03:33]** uh date range dot start date like that  
**[8:03:36]** very simple we're going to do the same  
**[8:03:38]** thing with end date so if date range dot  
**[8:03:41]** end date  
**[8:03:42]** we're gonna write updated  
**[8:03:44]** query that end date is equal to format  
**[8:03:47]** ISO and paid  
**[8:03:50]** sorry date range Dot and date like that  
**[8:03:54]** great so obviously we have to transform  
**[8:03:58]** our start and end date into Strings  
**[8:04:00]** because they're gonna go into our URL  
**[8:04:02]** That's How we'll be able to update This  
**[8:04:04]** Server component all right and now that  
**[8:04:07]** that is done all we can do is create our  
**[8:04:09]** final URL so const URL is equal to  
**[8:04:12]** qs.stringify URL open objects inside and  
**[8:04:17]** our URL is going to be just an empty  
**[8:04:19]** slash like this and our query is going  
**[8:04:22]** to be updated query which we modified  
**[8:04:24]** above and just make sure you add the  
**[8:04:27]** skip no true option in the end great  
**[8:04:32]** after we've done that we're going to  
**[8:04:33]** reset our step so we're going to write  
**[8:04:35]** set step three steps dot location  
**[8:04:39]** we're going to close the search model  
**[8:04:42]** so search model dot on the close like  
**[8:04:44]** that  
**[8:04:45]** and we're gonna use router.push URL so  
**[8:04:49]** this is actually going to apply all the  
**[8:04:52]** filters make sure you have this router  
**[8:04:54]** that push URL which pushes this  
**[8:04:57]** stringified URL which uses this query  
**[8:05:00]** which we will use regarding on all of  
**[8:05:02]** our filters and make sure you add all of  
**[8:05:05]** the dependencies it needs so that's  
**[8:05:07]** going to be step  
**[8:05:09]** search model location router guest  
**[8:05:13]** account room count bathroom count  
**[8:05:16]** make sure you don't misspell bathroom  
**[8:05:18]** like I did  
**[8:05:19]** so bathroom count  
**[8:05:21]** date range on next and params like that  
**[8:05:27]** great great job okay now let's create  
**[8:05:30]** our action label and secondary action  
**[8:05:32]** label for our next uh and back buttons  
**[8:05:35]** so const action label is going to be  
**[8:05:38]** used memo which you can import from  
**[8:05:40]** react  
**[8:05:42]** whoops  
**[8:05:44]** like this don't forget the dependency  
**[8:05:46]** array and we're going to write if step  
**[8:05:49]** is equal to steps.info in that case  
**[8:05:52]** we're going to return search because  
**[8:05:54]** it's going to be our last step and the  
**[8:05:56]** next click on the button is going to  
**[8:05:58]** push the URL here great otherwise we're  
**[8:06:02]** gonna return next because there is a  
**[8:06:04]** Next Step coming and make sure you put  
**[8:06:06]** step in the dependency array here great  
**[8:06:08]** and now for the secondary action label  
**[8:06:11]** we're going to do a similar function so  
**[8:06:12]** const secondary action label use memo  
**[8:06:17]** like this  
**[8:06:19]** and inside of that we're gonna check if  
**[8:06:22]** we are on the first step so if step is  
**[8:06:25]** equal to steps dot location in that case  
**[8:06:28]** we're going to return undefined because  
**[8:06:31]** there is no step to go back on that  
**[8:06:33]** point otherwise we're going to return  
**[8:06:36]** back like that and make sure you put  
**[8:06:38]** step in the dependency array of a  
**[8:06:40]** secondary action label great and now I'm  
**[8:06:43]** going to create our first body content  
**[8:06:46]** great so go ahead and write let by the  
**[8:06:48]** content it's important that it's left  
**[8:06:50]** because it we're going to change it  
**[8:06:51]** depending on the step like we did in the  
**[8:06:53]** rent model great so open body content  
**[8:06:55]** and write a div inside of that and let's  
**[8:06:58]** give the class name  
**[8:07:02]** and inside of that create a heading  
**[8:07:05]** which you can import from dot dot slash  
**[8:07:08]** heading so I'm just gonna order all of  
**[8:07:10]** this here like that great second import  
**[8:07:12]** heading from dot dot slash heading  
**[8:07:14]** because we are in the components folder  
**[8:07:16]** all right and this heading is a  
**[8:07:18]** self-closing tab it's going to have a  
**[8:07:20]** title of where do you wanna go like that  
**[8:07:23]** and the subtitle of find the perfect  
**[8:07:27]** location like that and just below that  
**[8:07:30]** we're going to import our country select  
**[8:07:33]** component which we already have created  
**[8:07:34]** when we created the rent model so import  
**[8:07:37]** country select from dot dot slash input  
**[8:07:39]** slash country select you can find all of  
**[8:07:40]** those here great I'm just going to put  
**[8:07:43]** this uh with the other components here  
**[8:07:46]** let's go ahead and let's actually add  
**[8:07:48]** some values to it so initial value is  
**[8:07:50]** going to be location which we have in  
**[8:07:52]** our uh use state right here  
**[8:07:55]** all right  
**[8:07:57]** and on change  
**[8:08:00]** we're going to have an arrow function  
**[8:08:01]** which accepts a value and it's going to  
**[8:08:03]** call uh  
**[8:08:05]** set location is going to pass it the  
**[8:08:08]** value as country select value like that  
**[8:08:12]** great and just below countries select  
**[8:08:15]** we're going to add an HR here and we're  
**[8:08:17]** going to add our map I'm going to give  
**[8:08:19]** it a prop of center of location question  
**[8:08:23]** mark dot lat LNG like that great I'm  
**[8:08:27]** going to use this body content now to  
**[8:08:28]** pass it here so I'm going to write body  
**[8:08:30]** bloody content like that and if you wait  
**[8:08:33]** a couple of seconds for it to update and  
**[8:08:36]** refresh you should see the new body  
**[8:08:38]** content in the filters if it's not  
**[8:08:40]** updating I'm just going to refresh  
**[8:08:42]** manually to load the newest version  
**[8:08:45]** all right so I just refreshed and there  
**[8:08:47]** we go we have our first step and if I  
**[8:08:50]** select Croatia for example you can see  
**[8:08:52]** how fast we've developed this because we  
**[8:08:54]** have all the components we need great  
**[8:08:56]** and now we're going to create uh The  
**[8:08:58]** Next Step which is date so go ahead and  
**[8:09:01]** just below this body content created if  
**[8:09:03]** step is equal to steps.day in that case  
**[8:09:08]** study content  
**[8:09:10]** is going to be another div  
**[8:09:14]** with a class name  
**[8:09:16]** of Plex black stash call gap-8 again  
**[8:09:19]** inside of that it's going to have  
**[8:09:22]** another heading component so heading  
**[8:09:26]** like this  
**[8:09:27]** it's going to have a title of when do  
**[8:09:30]** you plan to go  
**[8:09:33]** and the subtitle of make sure everyone  
**[8:09:36]** is pretty like that great and just below  
**[8:09:40]** that we're gonna add our calendar  
**[8:09:42]** component which you can import from dot  
**[8:09:45]** dot slash inputs slash calendar we  
**[8:09:47]** already have it we created it uh so it's  
**[8:09:49]** right here in components inputs it's  
**[8:09:51]** calendar right here we already created  
**[8:09:53]** it when we were creating our  
**[8:09:54]** reservations grow rate and now that we  
**[8:09:57]** have our calendar let's give it some  
**[8:09:58]** options here so value is going to be  
**[8:10:01]** date range  
**[8:10:03]** and on change is going to be an error  
**[8:10:06]** function which has a value and it's  
**[8:10:08]** going to use the function set date range  
**[8:10:10]** and pass in value dot selection so not  
**[8:10:13]** just value but value dot selection like  
**[8:10:16]** that perfect and before we move on uh  
**[8:10:19]** I'm gonna modify uh this action label  
**[8:10:22]** search  
**[8:10:23]** uh to actually be the the dynamic action  
**[8:10:26]** label like that great so now if we just  
**[8:10:30]** wait a couple of seconds it's gonna say  
**[8:10:32]** next here and if I click next uh oh yeah  
**[8:10:35]** we did not we did we didn't add uh a  
**[8:10:37]** proper unsubmit function here so instead  
**[8:10:40]** of on submit uh search model on open  
**[8:10:42]** modify the on submit here to call the  
**[8:10:45]** actual on submit function which we  
**[8:10:47]** created great so now just wait a couple  
**[8:10:50]** of seconds for you to update try and  
**[8:10:52]** click uh next again or again you can  
**[8:10:55]** just refresh the entire thing but there  
**[8:10:57]** you go I am on step two and I can see uh  
**[8:11:00]** the date range but I don't have the back  
**[8:11:02]** button so let's go ahead and let's just  
**[8:11:04]** add that so I'm going to write secondary  
**[8:11:07]** action  
**[8:11:08]** to be Dynamics it's going to be step is  
**[8:11:11]** equal to steps.location in that case  
**[8:11:14]** it's going to be undefined otherwise on  
**[8:11:17]** back like that so secondary action is  
**[8:11:19]** going to check if the current step is  
**[8:11:21]** steps.location and that case is going to  
**[8:11:23]** throw undefined otherwise it's going to  
**[8:11:25]** be on back so we don't want to display  
**[8:11:27]** the secondary action if the current step  
**[8:11:30]** is the first one great and make sure you  
**[8:11:33]** also add secondary action label which is  
**[8:11:36]** just the dynamic secondary action label  
**[8:11:40]** constant that we created alongside  
**[8:11:42]** action label so we have it right here  
**[8:11:44]** great  
**[8:11:46]** and there we go now we have our back  
**[8:11:48]** button and I can go back and you can see  
**[8:11:50]** how Croatia stays selected I can maybe  
**[8:11:52]** choose India I can go forward again  
**[8:11:55]** and you can see how now I am on my  
**[8:11:57]** calendar great great job okay and now  
**[8:12:00]** let's go into our last step which is  
**[8:12:02]** info so I'm gonna go and create if step  
**[8:12:05]** is equal to steps dot info like that in  
**[8:12:10]** that case our body content is going to  
**[8:12:12]** be a little bit different so  
**[8:12:14]** create a div right here give it a class  
**[8:12:16]** name  
**[8:12:17]** Flex Flex Dash call Gap Dash 8 like that  
**[8:12:22]** give it a heading again  
**[8:12:27]** like that give it a title of more  
**[8:12:31]** information and a subtitle of find your  
**[8:12:35]** perfect place like that great and now  
**[8:12:39]** we're gonna add our counter component  
**[8:12:41]** which we also have  
**[8:12:43]** and you can import counter from dot dot  
**[8:12:46]** slash input slash counter so the same  
**[8:12:47]** way we did with country select calendar  
**[8:12:49]** and counter great  
**[8:12:52]** I'm going to go here to the bottom and  
**[8:12:54]** let's give some props to this counter  
**[8:12:56]** here so uh the title is going to be yes  
**[8:13:00]** the subtitle is going to be how many  
**[8:13:03]** guests are coming like that the value is  
**[8:13:07]** going to be guest count and the on  
**[8:13:09]** Change is Gonna Be a narrow function  
**[8:13:12]** which passes the uh guest count value to  
**[8:13:15]** set yes  
**[8:13:17]** count value just like that great great  
**[8:13:21]** job I'm going to go ahead and click next  
**[8:13:23]** here great so we now have the option to  
**[8:13:25]** select how many guests we are passing  
**[8:13:27]** with us let's just copy this counter two  
**[8:13:29]** more times for the second one  
**[8:13:31]** we're gonna write rooms and how many uh  
**[8:13:34]** rooms  
**[8:13:36]** do you need and instead of a guest count  
**[8:13:39]** and set guess down here we're going to  
**[8:13:41]** use Rune count and here we're gonna  
**[8:13:43]** write set room down like that and for  
**[8:13:46]** the last one it's going to be bathrooms  
**[8:13:49]** so it's gonna ask how many bathrooms  
**[8:13:53]** do you need instead of gas counts gonna  
**[8:13:56]** be bathroom count and instead of set  
**[8:13:58]** guest count is going to need set  
**[8:14:00]** bathroom down like that great great job  
**[8:14:04]** let's just wait a second for this to  
**[8:14:06]** refresh  
**[8:14:09]** great and now we have it right here and  
**[8:14:12]** you can see how I can individually  
**[8:14:14]** control all of these values great and  
**[8:14:16]** I'm going to select a date right here  
**[8:14:18]** for example and I'm gonna select uh  
**[8:14:21]** grease here  
**[8:14:23]** right you can see how everything stays  
**[8:14:25]** selected and once I click on search if  
**[8:14:27]** you take a close look in our URL you can  
**[8:14:29]** see that it just added a bunch of  
**[8:14:31]** filters which is exactly uh what we want  
**[8:14:34]** so we're going to use these filters uh  
**[8:14:37]** to send it to our server component and  
**[8:14:39]** you can also notice how it also has our  
**[8:14:41]** category because I have selected  
**[8:14:42]** windmills if you don't that's completely  
**[8:14:44]** okay you can try and click on  
**[8:14:46]** Countryside or islands and your category  
**[8:14:48]** should just be added here maybe it's  
**[8:14:50]** added at the end don't worry but it  
**[8:14:52]** should not reset your entire URL great  
**[8:14:54]** and now let's actually modify our get  
**[8:14:58]** listings action so I'm going to close  
**[8:14:59]** everything here and I'm going to app  
**[8:15:01]** actions get listings again let's  
**[8:15:04]** actually modify this now so it takes in  
**[8:15:07]** consideration every single of the  
**[8:15:09]** parameters which we just passed and  
**[8:15:11]** gives us the perfect result that we want  
**[8:15:14]** great so in this eye listings parents  
**[8:15:17]** where we just added our user ID let's  
**[8:15:19]** also add yes count which is an optional  
**[8:15:22]** number let's add account which is also  
**[8:15:25]** an optional number  
**[8:15:27]** let's add bathroom account which is also  
**[8:15:30]** an optional number here let's add the  
**[8:15:33]** start date which is an optional string  
**[8:15:35]** and date it is also an optional string  
**[8:15:38]** location value which is an optional  
**[8:15:41]** string and category which is an optional  
**[8:15:43]** string so everything is optional because  
**[8:15:45]** we don't have to select anything here  
**[8:15:47]** great and now instead of just extracting  
**[8:15:50]** user ID let's collapse this and extract  
**[8:15:52]** all of our values so user ID room count  
**[8:15:56]** guest count bathroom count location  
**[8:15:59]** value start date and date and category  
**[8:16:03]** like that so let's just make sure we  
**[8:16:05]** have user date guest count room count  
**[8:16:07]** math room count start date end date  
**[8:16:09]** location value and category great great  
**[8:16:11]** great job all right and now we're going  
**[8:16:13]** to use the same principle we did with  
**[8:16:15]** this user ready to create all kinds of  
**[8:16:18]** combinations so just below user ID go  
**[8:16:19]** ahead and write if  
**[8:16:21]** category  
**[8:16:22]** so if there is a category we're going to  
**[8:16:24]** write query.category to be equal to  
**[8:16:26]** category like that below category you're  
**[8:16:29]** going to write if  
**[8:16:31]** roon count  
**[8:16:34]** from count we're gonna write query dot  
**[8:16:37]** Rune count open an object inside and  
**[8:16:40]** we're going to write GTE which means  
**[8:16:42]** greater than or equal and just add a  
**[8:16:45]** plus Rune count  
**[8:16:46]** so it's important that you add this plus  
**[8:16:49]** right here because that is going to  
**[8:16:51]** transform this room count which is  
**[8:16:53]** initially a type of string when we send  
**[8:16:56]** it uh into a definite number great and  
**[8:17:00]** we're gonna query all these things which  
**[8:17:03]** have either the equal amount of room  
**[8:17:04]** count that the user sent or more than  
**[8:17:07]** that but we're gonna filter out  
**[8:17:08]** everything that has less rooms that we  
**[8:17:11]** need so we actually get the result that  
**[8:17:13]** we need great and you can copy this and  
**[8:17:16]** we're going to reuse it the same way uh  
**[8:17:18]** for bathroom count and guest count as  
**[8:17:20]** well so go ahead and write uh sorry  
**[8:17:24]** guest count  
**[8:17:25]** and write query dot yes count and the  
**[8:17:30]** same thing guess count right here great  
**[8:17:32]** now uh here do the same thing for  
**[8:17:35]** bathroom account if query.bathroom count  
**[8:17:39]** just write bathroom count like that  
**[8:17:42]** great so what's important is that you  
**[8:17:44]** have to use this GTE and that you put a  
**[8:17:46]** plus in front of every of these values  
**[8:17:48]** right here great and now that we have  
**[8:17:51]** our bathrooms count let's add our  
**[8:17:53]** location filter so if location value in  
**[8:17:57]** that case we're going to add query dot  
**[8:17:59]** location value is equal to location  
**[8:18:02]** value like that and now we're going to  
**[8:18:06]** create the filter for our date range so  
**[8:18:09]** we are going to filter out all listings  
**[8:18:11]** which have a reservation in our desired  
**[8:18:14]** date range so this is going to be the  
**[8:18:15]** most complicated filter but it's not  
**[8:18:17]** that hard to understand let's go ahead  
**[8:18:19]** and write if  
**[8:18:20]** start date and end date so we need to  
**[8:18:23]** have both  
**[8:18:25]** we're going to write query dot not so we  
**[8:18:29]** are going to use reverse filtering on  
**[8:18:31]** this so we uh we're going to write a  
**[8:18:33]** filter that actually finds all of this  
**[8:18:36]** uh listings inside this date range but  
**[8:18:38]** by using query.not we can reverse that  
**[8:18:41]** logic so go ahead and open an object on  
**[8:18:44]** query.not and write reservations like  
**[8:18:47]** that inside of that open an object and  
**[8:18:51]** write sum inside of that open another  
**[8:18:54]** object and write capital or inside of  
**[8:18:57]** that you're going to open an array like  
**[8:18:59]** this and first let's define the first  
**[8:19:02]** combination which is going to be end  
**[8:19:04]** date open an object here and write gpe  
**[8:19:09]** start date and below that write start  
**[8:19:13]** date  
**[8:19:14]** LTE start date  
**[8:19:17]** like that and below this create another  
**[8:19:21]** object in this or array right here and  
**[8:19:24]** write start date  
**[8:19:27]** LTE end date  
**[8:19:30]** and end date open an object and write  
**[8:19:33]** GTE and  
**[8:19:35]** date like that so basically what we do  
**[8:19:38]** here is we use these two combinations to  
**[8:19:42]** ensure that we filter out all kinds of  
**[8:19:45]** uh conflicts in reservations so uh if  
**[8:19:50]** there is a single day in the reservation  
**[8:19:53]** date range we are going to filter out  
**[8:19:55]** that listing because we cannot create a  
**[8:19:58]** full booking on that so you can play  
**[8:20:00]** around with this logic but I find this  
**[8:20:02]** to be the most useful one to filter out  
**[8:20:05]** our dates great and you can save this  
**[8:20:08]** and that is automatically going to be  
**[8:20:10]** added here in the query right here and  
**[8:20:12]** you can see how my listing updated it  
**[8:20:14]** because all of this uh all of these  
**[8:20:17]** queries have now been required and I can  
**[8:20:19]** click remove all filters and that is  
**[8:20:20]** going to redirect me here great so in  
**[8:20:23]** order to make this a little bit work a  
**[8:20:26]** little bit better uh you can you can  
**[8:20:29]** actually go ahead and try right now so  
**[8:20:30]** let's instead of Greece let's just  
**[8:20:32]** refresh everything so refresh that you  
**[8:20:34]** are on the blank page here  
**[8:20:38]** all right and now we have one listing in  
**[8:20:42]** Croatia you might have it somewhere else  
**[8:20:43]** so go ahead and try and select for  
**[8:20:45]** example Aruba I'm going to click next  
**[8:20:47]** next and search and I have nothing in  
**[8:20:50]** here but if I go and change Aruba to  
**[8:20:53]** Croatia and click on next next next you  
**[8:20:57]** can see that the Croatia appears because  
**[8:20:59]** our search filter is working now go  
**[8:21:02]** ahead and I'm going to add a reservation  
**[8:21:04]** to uh this creation property here and  
**[8:21:07]** I'm going to see if I can filter it out  
**[8:21:09]** using the new filters so just click on  
**[8:21:12]** this reservation wait for sorry for on  
**[8:21:14]** this listing uh wait a moment for it to  
**[8:21:16]** compile  
**[8:21:18]** all right and what I'm going to select  
**[8:21:20]** here I'm going to select so April from  
**[8:21:23]** 9th to 15th I'm going to reserve this  
**[8:21:25]** whole week right here so I'm gonna go in  
**[8:21:28]** April 9 to 15 and Reserve an entire week  
**[8:21:30]** here  
**[8:21:32]** let's just wait a second for this to  
**[8:21:34]** complete  
**[8:21:35]** great so I created this booking from 9th  
**[8:21:39]** to 15th I should be redirected to slash  
**[8:21:42]** trips now great so I have this  
**[8:21:44]** reservation here and let's go back into  
**[8:21:46]** our home page here and I'm gonna go and  
**[8:21:49]** select Croatia again but what I'm gonna  
**[8:21:51]** do is I'm gonna create I'm gonna search  
**[8:21:53]** that uh inside of this you know we know  
**[8:21:56]** that we created a reservation in this  
**[8:21:57]** week so I'm gonna go ahead and try and  
**[8:21:59]** select from 10th to 14th for example so  
**[8:22:02]** something inside of that I'm going to  
**[8:22:03]** click next and search and you can see I  
**[8:22:06]** have no matches for that because we  
**[8:22:08]** filtered out Croatia because we just  
**[8:22:11]** created a reservation for that but if  
**[8:22:12]** you go into my trips for example  
**[8:22:15]** and cancel the reservation here  
**[8:22:19]** and now go back into Airbnb here and I'm  
**[8:22:22]** going to select Croatia again and I'm  
**[8:22:24]** going to select this one more time and  
**[8:22:27]** click search now you can see that now we  
**[8:22:30]** find this reservation amazing amazing  
**[8:22:33]** job you finished the complicated part  
**[8:22:35]** you finished uh uh the actual search  
**[8:22:38]** filters here and I'm just going to  
**[8:22:40]** create a couple of more of this listings  
**[8:22:42]** so we can actually see how this looks  
**[8:22:44]** better great so I created three listings  
**[8:22:47]** here one is Arctic one is modern and one  
**[8:22:50]** is I'm gonna go and refresh all of  
**[8:22:52]** my filters here and let's try and query  
**[8:22:55]** but by our categories so I'm gonna click  
**[8:22:57]** on Beach and you can see how that only  
**[8:23:00]** shows Croatia because only Croatia has  
**[8:23:02]** the beach property and we do that using  
**[8:23:04]** this  
**[8:23:05]** uh where is it category filter right  
**[8:23:09]** here if I try and click on Modern you  
**[8:23:13]** can see that only Greece shows up and if  
**[8:23:14]** we try and click on Arctic you can see  
**[8:23:16]** that only uh Antarctica shows up great  
**[8:23:19]** great job and let's try and let's uh  
**[8:23:22]** filter something else so let's see how  
**[8:23:24]** many uh this has three rooms right here  
**[8:23:28]** so let's go and let's filter by rooms  
**[8:23:30]** for example I'm gonna go here it doesn't  
**[8:23:32]** matter where we go uh doesn't matter  
**[8:23:34]** when we go but I need a minimum of two  
**[8:23:37]** rooms  
**[8:23:38]** and you can see how it filtered out the  
**[8:23:41]** place which doesn't have two rooms so  
**[8:23:43]** only Antarctic and Croatia have a  
**[8:23:45]** minimum uh which they have three rooms  
**[8:23:47]** but that is more than we need but enough  
**[8:23:49]** to not filter that out but if I uh reset  
**[8:23:52]** my filters you can see that Europe  
**[8:23:54]** Greece has only one room and that's why  
**[8:23:56]** it was removed great great job so you  
**[8:24:00]** finished the pretty much the entire  
**[8:24:01]** application uh what's left now is to add  
**[8:24:05]** the loaders so I'm gonna go ahead and do  
**[8:24:07]** that now so if you open your project  
**[8:24:10]** right here and if you go into app uh you  
**[8:24:14]** might have heard that we have a couple  
**[8:24:15]** of new reserved names which you can use  
**[8:24:17]** either in the root or in individual  
**[8:24:19]** Pages like here so alongside page.tsx  
**[8:24:23]** and layout does TSX we also have error  
**[8:24:26]** and loading.dsx so first I want to  
**[8:24:29]** create a loading one so go into app and  
**[8:24:32]** create a new file called  
**[8:24:34]** loading.dsx right here and inside of  
**[8:24:37]** that I'm going to import loader  
**[8:24:40]** which we actually don't have created yet  
**[8:24:42]** so let's just write it like this for now  
**[8:24:44]** let's say const loading  
**[8:24:49]** and just return a div which says loading  
**[8:24:53]** Three Dots and make sure you export  
**[8:24:55]** people  
**[8:24:56]** loading like that  
**[8:24:59]** and now if you refresh this error is  
**[8:25:01]** going to go away uh because we uh export  
**[8:25:04]** the default  
**[8:25:05]** great and you can see now I have for  
**[8:25:07]** some time I have this loading component  
**[8:25:10]** right here uh great  
**[8:25:13]** and if you're by any chance stuck on the  
**[8:25:15]** loading page you can just hit refresh so  
**[8:25:17]** it loads everything again now instead of  
**[8:25:19]** this loading text I want to create an  
**[8:25:21]** actual loader so let's go ahead and  
**[8:25:23]** let's go into our components and let's  
**[8:25:25]** create a new file called loader  
**[8:25:29]** loader.tsx like that great let's mark  
**[8:25:32]** this as use client component and first  
**[8:25:36]** things first let's install a package so  
**[8:25:37]** I'm going to shut down my session here  
**[8:25:39]** and write npm install react Dash  
**[8:25:41]** Spinners like that  
**[8:25:43]** let's wait a second for this to install  
**[8:25:45]** all right and I'm going to import  
**[8:25:49]** puff loader from react Spinners and feel  
**[8:25:53]** free to run npm run that again just make  
**[8:25:55]** sure that you refresh your application  
**[8:25:58]** great and in this loader I'm going to  
**[8:26:00]** write const loader  
**[8:26:03]** don't forget to ask for default loader  
**[8:26:06]** at the end right here and all I'm going  
**[8:26:08]** to write is return  
**[8:26:10]** div  
**[8:26:12]** and I'm gonna be I'm gonna give it a  
**[8:26:14]** class name  
**[8:26:16]** of H dash  
**[8:26:20]** 70 VH Flex Flex slash call justify  
**[8:26:26]** Dash Center item slash Center like that  
**[8:26:30]** and inside of that I'm going to use the  
**[8:26:32]** pop loader which we just imported which  
**[8:26:34]** is a self closing tag right here and I'm  
**[8:26:36]** going to write a size I'm going to give  
**[8:26:38]** it a size of 100 and color of red like  
**[8:26:42]** that and I'm Gonna Save this file and  
**[8:26:44]** let's just wait uh for a second for this  
**[8:26:46]** to refresh properly  
**[8:26:48]** great and now we can go ahead and try  
**[8:26:51]** and click on some of your favorites some  
**[8:26:54]** of your reservations and for me it loads  
**[8:26:57]** pretty fast but there is a chance that  
**[8:26:59]** you can catch it loading somewhere uh  
**[8:27:01]** you can maybe reduce your  
**[8:27:03]** um CPU power in the network tab uh but  
**[8:27:07]** I'm just going to click around until I  
**[8:27:09]** can catch it in action so I'm going to  
**[8:27:10]** refresh one more time  
**[8:27:12]** and just to make sure it's here oh yeah  
**[8:27:14]** it's actually not here because we have  
**[8:27:16]** to go back into my bed I forgot we have  
**[8:27:18]** to go back into loading the TSX right  
**[8:27:20]** here and replace this uh div loading  
**[8:27:23]** with an actual loader I'm sorry I  
**[8:27:26]** completely forgot so you can write  
**[8:27:27]** loading like this and just import it  
**[8:27:30]** sorry loader and import it from dot  
**[8:27:33]** slash components uh Slash loader like  
**[8:27:35]** that go ahead and save that and now I  
**[8:27:38]** can try  
**[8:27:40]** okay wait for the page to refresh again  
**[8:27:44]** all right and let's see if we will be  
**[8:27:46]** able to catch it here  
**[8:27:48]** if it loads too fast of course you're  
**[8:27:50]** not gonna see it but uh go ahead and try  
**[8:27:53]** and click on these categories  
**[8:27:57]** okay we cannot see it here let's try on  
**[8:28:00]** reservations and did you see it we have  
**[8:28:03]** a little owner I know it's hard to see  
**[8:28:04]** but yeah uh basically the more data you  
**[8:28:08]** add here or try and click on a single  
**[8:28:10]** listing and you will be able to see more  
**[8:28:13]** and more loaders so I didn't have enough  
**[8:28:15]** data for this loaders to display but uh  
**[8:28:18]** if you play around if you go into your  
**[8:28:19]** trips your reservations and your  
**[8:28:21]** properties you're going to be able to  
**[8:28:23]** catch a blink of that loader so right  
**[8:28:26]** now I'm trying to click here  
**[8:28:28]** let's try and go back maybe  
**[8:28:30]** yeah you can see how it was loading for  
**[8:28:33]** a second there uh great great job and  
**[8:28:35]** now I want to do the very same thing for  
**[8:28:37]** the error page right so let's close  
**[8:28:40]** everything up here and inside app folder  
**[8:28:42]** create a new file error that's the SX  
**[8:28:45]** and just mark this as use client  
**[8:28:49]** and import  
**[8:28:51]** use effect  
**[8:28:53]** from react like that you can see how it  
**[8:28:55]** already detects something so go ahead  
**[8:28:57]** and write an interface interface error  
**[8:29:00]** State props  
**[8:29:02]** give it a prop error which is a type of  
**[8:29:05]** error like that and write const error  
**[8:29:08]** state which is a react functional  
**[8:29:11]** component which accepts error Spade  
**[8:29:13]** props  
**[8:29:15]** like that  
**[8:29:16]** and just destructure the error from  
**[8:29:18]** there  
**[8:29:20]** and right completely Arrow function like  
**[8:29:22]** here  
**[8:29:23]** and just remember to export default  
**[8:29:25]** error  
**[8:29:26]** State like that great and inside the  
**[8:29:30]** error State you want to write a use  
**[8:29:33]** effect like this  
**[8:29:38]** and what you're going to do is you're  
**[8:29:40]** gonna add the error in the dependency  
**[8:29:42]** array and just write console.log error  
**[8:29:46]** like that and instead of console.log you  
**[8:29:49]** can actually use console.error or you  
**[8:29:51]** can use your analytics to send it  
**[8:29:53]** somewhere and we're going to return  
**[8:29:56]** empty state which you can import from  
**[8:29:59]** dot slash components slash empty state  
**[8:30:01]** right here  
**[8:30:03]** and just pass in the title  
**[8:30:07]** and a subtitle of something went wrong  
**[8:30:11]** like that great and if you really want  
**[8:30:15]** to test out this error State uh you can  
**[8:30:18]** go ahead and go into app into page  
**[8:30:20]** that's the SX and right here what I'm  
**[8:30:22]** going to do is I'm just gonna throw new  
**[8:30:25]** error  
**[8:30:27]** something went wrong like this so I'm  
**[8:30:29]** going to purposely throw an error to see  
**[8:30:31]** if our page is going to catch that so  
**[8:30:34]** I'm just going to refresh everything  
**[8:30:35]** here  
**[8:30:38]** all right and you can see our loader in  
**[8:30:41]** action here  
**[8:30:43]** and there you go so this is the loader  
**[8:30:45]** now  
**[8:30:46]** let's just wait a moment  
**[8:30:50]** and there we go we have our uh error  
**[8:30:53]** page right here and we have one error  
**[8:30:55]** right here so we handle the error with  
**[8:30:57]** the page great and make sure you just  
**[8:30:58]** remove this throw a new error here  
**[8:31:01]** all right so we have two things left to  
**[8:31:03]** do here and one of them is when we apply  
**[8:31:06]** a search filter for example Croatia  
**[8:31:08]** right here and I select let's say uh  
**[8:31:12]** three days like this and add five guests  
**[8:31:15]** we want that to appear in this search  
**[8:31:17]** bar right here at the top so let's go  
**[8:31:19]** ahead and do that  
**[8:31:21]** let's go into our components again and  
**[8:31:24]** let's go into navbar into search.dsx in  
**[8:31:28]** just above our search model let's  
**[8:31:30]** actually add const params equal to use  
**[8:31:33]** search params from next slash navigation  
**[8:31:36]** like that and make sure you execute the  
**[8:31:39]** hook  
**[8:31:39]** and let's also import our get by value  
**[8:31:43]** from use countries hook which you can  
**[8:31:46]** import from add slash app slash hooks  
**[8:31:48]** use countries which we created in one of  
**[8:31:50]** the previous parts now let's get  
**[8:31:52]** individual fields which we will need in  
**[8:31:55]** this search component from the  
**[8:31:56]** parameters so cons location value is  
**[8:31:59]** equal to params question mark get  
**[8:32:02]** location value  
**[8:32:04]** you can just copy this a couple of times  
**[8:32:06]** we're going to do the frame for start  
**[8:32:07]** date so go ahead and write start date  
**[8:32:09]** Paramus get start date and date forums  
**[8:32:14]** get end date and guest count forums get  
**[8:32:18]** yes count like that  
**[8:32:20]** now let's define our location label so  
**[8:32:23]** const location  
**[8:32:24]** table is equal to use memo which you can  
**[8:32:27]** import from react right here I'm going  
**[8:32:28]** to put it to the top  
**[8:32:30]** and just open a function inside  
**[8:32:33]** don't forget the dependency array and  
**[8:32:36]** its location value is present in our  
**[8:32:39]** parameters for getting the return yet by  
**[8:32:42]** value uh location value as string  
**[8:32:46]** question mark dot label like that  
**[8:32:49]** otherwise return  
**[8:32:51]** anywhere like that so just make sure you  
**[8:32:54]** return inside this if close and return  
**[8:32:56]** uh yeah anywhere like that and fill the  
**[8:33:00]** dependency array with get by value and  
**[8:33:03]** location uh value like that great now  
**[8:33:08]** let's write our duration label so  
**[8:33:11]** consideration label  
**[8:33:13]** is equal to use memo as well I'm just  
**[8:33:16]** gonna scroll a bit like this  
**[8:33:21]** plus duration label is checking for  
**[8:33:23]** start date and end date and if they are  
**[8:33:27]** both available first Define start so new  
**[8:33:30]** date start date as string const and new  
**[8:33:35]** date and date as string like that and  
**[8:33:40]** just create a let div equals the  
**[8:33:43]** difference in days  
**[8:33:45]** which you can import from date slash FNS  
**[8:33:49]** like here I'm going to put it to the top  
**[8:33:52]** and you're going to pass in the end and  
**[8:33:54]** start like that great and you're just  
**[8:33:58]** gonna add uh one check here so if this  
**[8:34:01]** is equal to zero in that case the is  
**[8:34:05]** equal to one like that and just return  
**[8:34:08]** open template little strings like this  
**[8:34:11]** and write this special object with days  
**[8:34:15]** like that whoops  
**[8:34:16]** so this days like that and outside this  
**[8:34:19]** it closed just right return any week  
**[8:34:23]** like that and fill the dependency array  
**[8:34:25]** we start date and end date like that and  
**[8:34:30]** uh now we just have to write the guest  
**[8:34:31]** label so cons cast label is equal to use  
**[8:34:34]** memo as well  
**[8:34:38]** and it gets count in that case return  
**[8:34:41]** template literal strings  
**[8:34:44]** and inside just right  
**[8:34:46]** uh guest count yes like that otherwise  
**[8:34:52]** return add guests like this and you just  
**[8:34:56]** have to pass in the guest account like  
**[8:34:59]** that great  
**[8:35:00]** right now we're gonna replace this  
**[8:35:02]** hard-coded labels here so instead of  
**[8:35:05]** anywhere it's going to be location label  
**[8:35:07]** so replace this anywhere right here with  
**[8:35:10]** location label uh like that and you can  
**[8:35:13]** see how it changed to Croatia because  
**[8:35:14]** Croatia is set in the URLs and a week is  
**[8:35:17]** going to be replaced with  
**[8:35:19]** duration label  
**[8:35:22]** like that  
**[8:35:23]** you can see how it now says two days  
**[8:35:26]** and add guests is going to be replaced  
**[8:35:29]** with guess label  
**[8:35:32]** sorry guest label like that great you  
**[8:35:36]** can save that  
**[8:35:38]** and there we go we have Croatia two days  
**[8:35:40]** four yes if I change this for example uh  
**[8:35:43]** to India  
**[8:35:46]** and let's select  
**[8:35:47]** another thing let's add more guests  
**[8:35:49]** search and you can see how it modifies  
**[8:35:52]** that as well great and one thing I want  
**[8:35:55]** to bring to your attention  
**[8:35:57]** is if we log out for example  
**[8:36:01]** great and if I try and manually go to  
**[8:36:04]** slash favorites and you can see how it  
**[8:36:06]** actually says no favorites font here  
**[8:36:08]** even though I'm not logged in so we  
**[8:36:10]** don't want that to happen so let's go  
**[8:36:12]** ahead and create a new file  
**[8:36:14]** uh not in app not in components no just  
**[8:36:17]** in the root of your entire project  
**[8:36:19]** create a new file  
**[8:36:21]** middleware.ts like that and inside that  
**[8:36:25]** middleware.ds you're going to export  
**[8:36:28]** default  
**[8:36:30]** from next dash out slash sorry  
**[8:36:34]** next dash out slash middleware like that  
**[8:36:38]** and just export const config  
**[8:36:42]** matcher  
**[8:36:44]** open an array and inside we're going to  
**[8:36:46]** protect all of our routes which need to  
**[8:36:48]** be protected and those routes are slash  
**[8:36:50]** trips  
**[8:36:51]** go ahead and copy this a couple of times  
**[8:36:53]** so slash trips slash reservations  
**[8:36:57]** slash properties and slash favorites  
**[8:37:00]** like this go ahead and shut down the  
**[8:37:03]** application and start it again  
**[8:37:07]** I'm just gonna go back to the root  
**[8:37:10]** like this  
**[8:37:11]** let's wait a second for all of this to  
**[8:37:13]** compile and let's try and manually go to  
**[8:37:16]** localhost 3000 slash favorites while we  
**[8:37:19]** are logged out and see what happens  
**[8:37:23]** great you can see that we are reverted  
**[8:37:25]** back to slash and we have a callback  
**[8:37:28]** back to favorites so we cannot be logged  
**[8:37:31]** out and access our favorites but if I  
**[8:37:33]** log in  
**[8:37:35]** foreign  
**[8:37:38]** go to my favorites for example there  
**[8:37:41]** should be no problem just like that  
**[8:37:43]** great great job you finish the entire  
**[8:37:45]** project all that's left is to deploy on  
**[8:37:47]** reversal  
**[8:37:49]** alright and in order to deploy this on  
**[8:37:51]** Verso what we have to do is you have to  
**[8:37:54]** push this current repository you have  
**[8:37:56]** into your GitHub account so I have this  
**[8:38:00]** video Airbnb repository in which I was  
**[8:38:03]** building this and in which I am  
**[8:38:05]** recording right now so all I run was npm  
**[8:38:08]** run lint to make sure that there are no  
**[8:38:10]** errors in our page so warnings are okay  
**[8:38:13]** but make sure you fix any errors that  
**[8:38:15]** you might have and just push this into  
**[8:38:17]** the master Branch right here and now I'm  
**[8:38:20]** gonna go into my virtual I'm going to  
**[8:38:22]** click add new to my account right here  
**[8:38:24]** I'm going to select video Airbnb  
**[8:38:27]** and what I have to do is I have to add  
**[8:38:29]** some environment variables here so for  
**[8:38:31]** that you can go into your dot  
**[8:38:33]** environment file right here and if you  
**[8:38:36]** want you can just copy  
**[8:38:38]** everything like this and you can just  
**[8:38:40]** paste it in here and it's going to  
**[8:38:42]** populate everything just like that great  
**[8:38:45]** and after that you can just go ahead and  
**[8:38:48]** click uh deploy but I'm going to change  
**[8:38:50]** the name of this so don't use Airbnb in  
**[8:38:52]** your names I'm just going to change this  
**[8:38:53]** to a video uh rent example don't use  
**[8:38:56]** Airbnb in the URL main because you might  
**[8:38:58]** get a flagged for phishing and just  
**[8:39:01]** click deploy  
**[8:39:09]** and just like that we successfully  
**[8:39:12]** deployed our project you're gonna get a  
**[8:39:14]** screen similar to this uh let's just  
**[8:39:17]** wait so it assigns everything great so  
**[8:39:19]** you can see it loaded successfully and  
**[8:39:21]** now I have it right here you can see  
**[8:39:24]** everything loads I have the URL uh I can  
**[8:39:27]** individually click on it and see how  
**[8:39:28]** it's much faster in production that's  
**[8:39:30]** great and you can actually see the  
**[8:39:32]** loading States you see it's lightning  
**[8:39:34]** fast in production changing anything is  
**[8:39:36]** very very fast here you can see how we  
**[8:39:38]** have our login models if we try to like  
**[8:39:40]** we have the login model uh you can go  
**[8:39:42]** and search anything it's going to work  
**[8:39:46]** amazing amazing job and one thing I want  
**[8:39:49]** you to notice that if once you get this  
**[8:39:52]** deployed on Virtual you're gonna need to  
**[8:39:54]** change uh your all out uh URLs right  
**[8:39:58]** here so you can no longer use localhost  
**[8:40:00]** right here instead you're gonna have to  
**[8:40:02]** use whatever is  
**[8:40:04]** uh in the uh in your url that was  
**[8:40:07]** assigned so in my case uh it's this so I  
**[8:40:10]** can just update the application and you  
**[8:40:12]** also have to go back into  
**[8:40:14]** um Google Cloud right here and just  
**[8:40:17]** change that as well like that and save  
**[8:40:20]** that  
**[8:40:20]** to ensure that your all outs are working  
**[8:40:23]** great great job thank you so much for  
**[8:40:25]** watching this video please remember to  
**[8:40:27]** leave a like share and subscribe and  
**[8:40:29]** comment if you like this video and see  
**[8:40:32]** you in the next one  