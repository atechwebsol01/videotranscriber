# Full Stack E-Commerce + Dashboard & CMS: Next.js 13 App Router, React, Tailwind, Prisma, MySQL, 2023

**Length:** 10:41:33 · **Source:** <https://youtu.be/5miHyP6lExg?si=cDq4ywi0ROXfaGC6> · **Transcribed:** 2026-07-11 18:02

---

**[0:00]** hey there my name is Antonio and welcome  
**[0:03]** to the newest e-commerce project on my  
**[0:05]** channel in this video you're going to  
**[0:08]** build not one but two separate projects  
**[0:12]** on my left side right here I have the  
**[0:14]** actual e-commerce store this project  
**[0:17]** will display all of the products which  
**[0:19]** are configured in our dashboard from my  
**[0:22]** right side right here and in this  
**[0:26]** e-commerce front you will be able to  
**[0:28]** Quick preview every project and add them  
**[0:31]** to cart you will also be able to  
**[0:33]** actually click on a specific category  
**[0:36]** and from here you can filter by color or  
**[0:39]** by size you also have the single product  
**[0:43]** page right here which holds a gallery of  
**[0:46]** multiple photos for that product it also  
**[0:50]** includes the related items list at the  
**[0:52]** bottom right here and of course we can  
**[0:56]** actually check out and that is going to  
**[0:58]** create an order in our dashboard so let  
**[1:01]** me demonstrate that real quick once I've  
**[1:04]** clicked check out right here I'm going  
**[1:06]** to get redirected to stripe and you can  
**[1:08]** see that I have white sunglasses  
**[1:10]** selected right here I'm going to go into  
**[1:12]** my orders here and you can see that I  
**[1:14]** already have an order for that but the  
**[1:17]** paid status is currently false so let's  
**[1:20]** go ahead and let me enter my email right  
**[1:23]** here let me enter a dummy phone number  
**[1:26]** right here let's add the stripe test  
**[1:28]** card like this let's give it my name  
**[1:31]** like that and let's give it some fake  
**[1:33]** street name just for now let's give it  
**[1:36]** some number and a city and once I check  
**[1:40]** out right here you're going to see two  
**[1:43]** things happen first we are redirected  
**[1:46]** back and the item has been removed from  
**[1:47]** the store now because we don't want you  
**[1:50]** we don't want other users to spam you  
**[1:51]** with the purchases of items that are out  
**[1:54]** of stock and once I refresh my dashboard  
**[1:56]** right here you can see that now the  
**[1:58]** status of paid is true I have the total  
**[2:01]** price I have the address where I have to  
**[2:03]** deliver it and I have the phone number  
**[2:05]** of the customer who purchased this  
**[2:07]** product and once I go back to the  
**[2:08]** overview you can see that I just made my  
**[2:11]** second sale right here and my total  
**[2:13]** revenue has increased but this dashboard  
**[2:16]** is not only going to be able to handle  
**[2:19]** one e-commerce page no it's going to be  
**[2:21]** able to handle as many e-commerce Pages  
**[2:24]** as you want for example here I have the  
**[2:26]** suit store and I also have the shoe  
**[2:29]** store right here and once I select that  
**[2:31]** you can see that right here I have a  
**[2:33]** completely different Revenue a different  
**[2:35]** number of sales and all of my Billboards  
**[2:38]** and categories are completely different  
**[2:41]** and yes our admin will also generate API  
**[2:44]** routes for us so we can quickly check  
**[2:46]** them and connect them to any other  
**[2:48]** front-end application we want now I'm  
**[2:50]** going to demonstrate you how easy it is  
**[2:53]** to add a new category using this  
**[2:55]** dashboard so I'm going to select my suit  
**[2:57]** store because that is what I'm seeing  
**[2:59]** right here and let's play around and  
**[3:02]** let's change the title of this big  
**[3:04]** billboard right here so I'm going to go  
**[3:06]** into my Billboards I'm going to find  
**[3:09]** this one so explore the featured  
**[3:10]** collection and I'm going to click update  
**[3:13]** right here and let's change the featured  
**[3:16]** to special collection and save changes  
**[3:19]** and yes I can also upload a different  
**[3:21]** image if I want to now I'm going to  
**[3:23]** refresh here and just like that now it  
**[3:26]** says explore the special collection here  
**[3:28]** now let's demonstrate how easy it is to  
**[3:30]** add a completely new category which is  
**[3:32]** going to be displayed in our navigation  
**[3:34]** bar right here first I'm going to create  
**[3:36]** a new billboard and this billboard is  
**[3:38]** going to say explore the shirt  
**[3:41]** collection like that let's just not  
**[3:44]** misspell it I'm going to upload an image  
**[3:46]** using cloudinary so I'm going to select  
**[3:49]** an background image like this and once  
**[3:52]** it is uploaded I'm going to click done  
**[3:55]** right here so let's just wait a couple  
**[3:57]** of seconds for that to finish great and  
**[4:00]** now that I have this billboard ready I'm  
**[4:02]** going to click create right here and  
**[4:04]** that is created the new billboard right  
**[4:07]** here in my data table and yes I can  
**[4:09]** actually search for this on top of that  
**[4:11]** we also have the pagination ready now  
**[4:13]** I'm going to click on the categories  
**[4:15]** right here and I'm going to create a new  
**[4:16]** category and I'm going to name it shirts  
**[4:19]** like this and I'm going to select the  
**[4:21]** billboard to be explored the shirt  
**[4:22]** collection and I'm going to click create  
**[4:25]** and now I'm going to refresh right here  
**[4:28]** on my store and you you can see that I  
**[4:30]** have a new shirts page right here but  
**[4:33]** since we have not added any products  
**[4:35]** with the shirt category it is empty  
**[4:37]** right now so let's go ahead and let's  
**[4:39]** actually add some products here I'm  
**[4:41]** going to click on products right here  
**[4:43]** and I'm going to click add new but  
**[4:46]** before we do that let's actually explore  
**[4:47]** the sizes and the colors yes we can add  
**[4:50]** filters through this dashboard which are  
**[4:52]** then displayed right here so let's see  
**[4:54]** we have the colors blue red green and  
**[4:57]** black how about I add a new color called  
**[5:00]** White so I'm going to name the color  
**[5:02]** white and I'm going to give it a hex  
**[5:03]** value of white like this so let's just  
**[5:07]** make sure one two three one two three  
**[5:09]** like that and click create great and now  
**[5:11]** we have the new color and now let's add  
**[5:14]** a new size as well so we have large  
**[5:16]** medium and small and let's add extra  
**[5:19]** small XS like this and click create and  
**[5:23]** now I'm going to go into my products and  
**[5:26]** I'm going to click create new product so  
**[5:28]** first let's name this white shirt like  
**[5:31]** this let's give it a price of $59 so  
**[5:33]** it's a very expensive shirt and let's  
**[5:35]** give it a category of shirts a size of  
**[5:38]** extra small and a color of white and now  
**[5:41]** let's upload the actual image so I have  
**[5:44]** this prepared right here in my shirt  
**[5:46]** folder so I'm going to add two images  
**[5:48]** right here both of them are going to be  
**[5:50]** uploaded so let's just wait a second for  
**[5:52]** upload to finish great and now that I  
**[5:55]** have these products added I can select  
**[5:57]** whether I want this product to be  
**[5:59]** featured or not which means that this  
**[6:01]** product will appear on the homepage so  
**[6:03]** let's click featured for that and I'm  
**[6:05]** going to explain archived in just a  
**[6:07]** second now I'm going to click create and  
**[6:10]** you can see that now I have the white  
**[6:12]** shirt so let's refresh this uh route  
**[6:15]** right here and there we go we have the  
**[6:17]** new white shirt and you can see right  
**[6:19]** here I have the active Gallery in my  
**[6:21]** fast preview and I can try and filter by  
**[6:24]** white and you can see it's still here  
**[6:26]** but if I go on black for example no  
**[6:28]** results because we have not added  
**[6:30]** anything yet perfect and now let's go to  
**[6:33]** the store and you can see how my new  
**[6:35]** shirt is right here with the featured  
**[6:37]** projects that is because we have  
**[6:39]** selected featured true so if I go back  
**[6:42]** and update this product right here and  
**[6:44]** remove the featured check and save the  
**[6:46]** changes and then refresh my page you can  
**[6:49]** see that it is completely gone so let's  
**[6:51]** go ahead and let's bring that back now  
**[6:54]** so I'm going to update that and I'm  
**[6:56]** going to click featured again and I'm  
**[6:57]** going to save the changes and what I'm  
**[6:59]** going to do is I'm going to purchase  
**[7:01]** this white shirt and some sunglasses so  
**[7:03]** let's go ahead and let's add the white  
**[7:05]** shirt and let's add this Black  
**[7:07]** sunglasses right here you can see that I  
**[7:09]** have two items right here in my store  
**[7:12]** and what I'm going to do is I'm going to  
**[7:14]** demonstrate you that I can even refresh  
**[7:16]** this page and it's still going to stay  
**[7:18]** here so we're going to use special  
**[7:20]** storage to preserve this in our session  
**[7:23]** great and after this is done what I'm  
**[7:26]** going to do is I'm going to click check  
**[7:27]** out right here you've already seen seen  
**[7:29]** this but now I want to demonstrate that  
**[7:31]** to you with two products so you can see  
**[7:33]** that it combined the prices of these two  
**[7:35]** so now I'm just going to fill this out  
**[7:37]** again so I'm going to give it my  
**[7:39]** email I'm going to give it a fake phone  
**[7:42]** number like this I'm going to give it  
**[7:44]** the stripe test card like that and I'm  
**[7:48]** going to give my name let's give this a  
**[7:50]** test Street like that a random number  
**[7:54]** and a city and let's click pay again and  
**[7:58]** after that you're going to to notice  
**[8:00]** that this white shirt and the sunglasses  
**[8:03]** that we added will have this archived  
**[8:05]** status turn to true so I'm going to  
**[8:07]** refresh right now and there we go white  
**[8:09]** shirt is now archived if I go into this  
**[8:13]** details you can see that it's checked as  
**[8:14]** archived meaning that this product will  
**[8:16]** not appear anywhere in the store this is  
**[8:18]** a safety mechanism so that if our  
**[8:21]** product is out of stock users cannot  
**[8:23]** purchase it multiple times and now let's  
**[8:26]** look at our orders and you can see that  
**[8:29]** I have the white shirt and black  
**[8:31]** sunglasses along with my fake phone  
**[8:33]** number and my fake address and I have  
**[8:35]** the status paid true meaning that this  
**[8:38]** order is ready to be delivered so once  
**[8:41]** this is back in stock all I have to do  
**[8:43]** is go into my products find the white  
**[8:45]** shirt and let's go ahead and let's just  
**[8:49]** uncheck archived and save changes and  
**[8:51]** this brings it back into our stock so  
**[8:54]** I'm going to refresh this store again  
**[8:57]** and there we go our shirt is back here  
**[9:00]** with the featured products and it's  
**[9:02]** ready to be purchased one more time  
**[9:05]** perfect and this is how easy it is to  
**[9:08]** use our dashboard and this is something  
**[9:10]** you're going to build in this tutorial  
**[9:13]** on top of that our dashboard will also  
**[9:15]** support dark mode I think this is really  
**[9:18]** really cool and we're also going to play  
**[9:20]** around with clerk authentication so  
**[9:22]** we'll be able to connect multiple  
**[9:24]** accounts you will be able to add  
**[9:25]** multiactor authentication you'll be able  
**[9:28]** to modify your security change your  
**[9:30]** profiles whatever you want and you can  
**[9:33]** also choose the system along with the  
**[9:34]** light and dark you can also change your  
**[9:37]** store settings and let's say I want to  
**[9:40]** change from suit store to Shoe Store all  
**[9:42]** I have to do is change one environment  
**[9:44]** variable in my front end right here so I  
**[9:47]** go into settings and I just copy this uh  
**[9:50]** link right here perfect so I just  
**[9:53]** demonstrated to you everything we're  
**[9:55]** going to build this is the most advanced  
**[9:57]** project uh in my channel and I'm so  
**[10:00]** happy to share it with you and just the  
**[10:02]** last thing I want to show you is how  
**[10:04]** easy it is to create a new store so  
**[10:05]** let's say you want to have a laptop  
**[10:07]** store for example you can do that so  
**[10:09]** just create a new store and there we go  
**[10:11]** a complete blank slate no Billboards no  
**[10:14]** categories no sizes and no colors  
**[10:17]** meaning that you can create everything  
**[10:19]** from scratch and it's not going to get  
**[10:21]** mixed with what you already made in the  
**[10:23]** past and you can easily switch back to  
**[10:25]** suit store or shoe store so on top of  
**[10:28]** building a really cool and beautifully  
**[10:30]** designed e-commerce project you're also  
**[10:32]** going to build a fully functioning  
**[10:35]** software as a service which is a very  
**[10:37]** good explanation for what this dashboard  
**[10:39]** is capable of you can run this as a  
**[10:42]** complete Standalone project and modify  
**[10:44]** it to serve as a com as a dashboard for  
**[10:47]** something completely different I'm very  
**[10:49]** excited to share this with you and what  
**[10:51]** I want to say next is the Technologies  
**[10:54]** and prerequisites which are needed for  
**[10:56]** this tutorial so both of this project  
**[10:58]** both the e-commerce front end and the  
**[11:01]** actual dashboard will be uh built using  
**[11:05]** nex3 and we are going to be using the  
**[11:07]** newest uh app router the design on both  
**[11:11]** side is going to be using Tailwind but  
**[11:14]** in the dashboard we are going to use  
**[11:16]** Shad CN UI and radic UI for the database  
**[11:21]** we're going to use  
**[11:22]** MySQL Planet scale and we are going to  
**[11:25]** use an orm called Prisma which if you've  
**[11:27]** already looked at my previous Tut tutal  
**[11:29]** you might be familiar with so without  
**[11:32]** further Ado let's get  
**[11:34]** started so the first project we are  
**[11:37]** going to build is going to be the admin  
**[11:39]** dashboard and for that we're going to  
**[11:41]** use shaten UI so usually you might see  
**[11:44]** me working with the next 13  
**[11:46]** documentation page but now I'm going to  
**[11:49]** shat CN UI so you can see how to set up  
**[11:52]** a new next 13 project using shaten UI in  
**[11:56]** order to get to this website you can  
**[11:57]** either use the link in my descript  
**[11:59]** description or you can simply Google  
**[12:01]** shaten UI and click on the first link  
**[12:04]** right here and you can see you have a  
**[12:06]** display of some of the components  
**[12:08]** available in this beautiful project but  
**[12:10]** what I clicked on is the documentation  
**[12:13]** and I pressed on installation but first  
**[12:15]** let's explain a little bit about what  
**[12:17]** shet CN UI is so as it says right here  
**[12:20]** it is not a component Library what this  
**[12:24]** is comparing to is for example material  
**[12:26]** UI kit or chakra chakra and material y  
**[12:29]** kit are primary npm packages so you  
**[12:32]** cannot individually install uh let's say  
**[12:35]** a button but even if you could that is a  
**[12:38]** bit different from what shat CN UI  
**[12:40]** offers so shat CN UI is not a library in  
**[12:43]** any sense because what it offers you to  
**[12:46]** do is to copy and paste individual  
**[12:49]** components that you need into your  
**[12:51]** project and that gives you much more  
**[12:53]** configuration for example let's take a  
**[12:55]** look at the button element right here  
**[12:57]** you can see that right here we can use  
**[12:59]** the command line interface built by  
**[13:02]** shaten right here or you can click on  
**[13:05]** manual and then you can see the exact  
**[13:07]** code which is going to be added in your  
**[13:09]** project and you can see how here you can  
**[13:12]** modify whatever you want let's say you  
**[13:13]** want to change the radius you can change  
**[13:15]** it right here let's say you want to uh  
**[13:18]** rename the variance for example if you  
**[13:20]** don't want to call it distractive you  
**[13:21]** for example want to call it danger you  
**[13:23]** can change that right here so that's why  
**[13:26]** I think shat cnii is really cool because  
**[13:28]** it enables you to build your own  
**[13:29]** component system and you're not  
**[13:31]** dependent on any uh third party npm  
**[13:35]** Library which then needs to be updated  
**[13:37]** or maintained so let's get started and  
**[13:39]** let's go into this installation tab  
**[13:41]** right here and first thing we're going  
**[13:43]** to do is we're going to run the official  
**[13:45]** create next app so this is not related  
**[13:48]** to shat cnii this is the official uh  
**[13:50]** next3 setup so right here on the left I  
**[13:53]** have my visual studio code and I've  
**[13:55]** opened my terminal so I'm going to run  
**[13:58]** uh this exact command let's go ahead and  
**[14:00]** write npx  
**[14:01]** create-- app at latest so we use the  
**[14:05]** newest version and now let's name our  
**[14:07]** project something in my case this is  
**[14:09]** going to be e-commerce dadmin like this  
**[14:12]** let's give it a D- typescript so this  
**[14:15]** will automatically select the option  
**[14:17]** that the next 13 project is built using  
**[14:19]** typescript let's also give it an option  
**[14:21]** D- Tailwind so this is going to  
**[14:23]** pre-configure Tailwind for us in this  
**[14:25]** project and let's also give it a D- Sint  
**[14:28]** so you get a bit of linting available in  
**[14:30]** your project which is going to make your  
**[14:32]** code much better great and now just  
**[14:35]** press enter uh and let's see if we are  
**[14:37]** going to get a couple of prompts so in  
**[14:39]** my case I got this prompt you might not  
**[14:41]** get it if you already Ed this newest  
**[14:43]** version so I have to press Y and enter  
**[14:46]** great now I have the question of whether  
**[14:48]** I want to use the source directory so I  
**[14:50]** would highly suggest that you do exactly  
**[14:52]** what I do because using the source  
**[14:54]** directory will change a couple of stuff  
**[14:56]** you can still work with it of course but  
**[14:59]** for the sake of um going through this  
**[15:01]** tutorial with is Select no because I'm  
**[15:04]** going to select no as well so just press  
**[15:06]** enter and make sure no is selected uh if  
**[15:09]** you don't know how to choose between  
**[15:10]** this you can use arrow keys on your  
**[15:12]** keyboard so make sure no is highlighted  
**[15:14]** and press enter for the app router  
**[15:17]** please select yes this is very important  
**[15:19]** so next3 uh offers either Pages or app  
**[15:23]** router pages is the old way of working  
**[15:26]** with next we are going to use the app  
**[15:28]** router which is the new version which  
**[15:30]** heavily relies on server components  
**[15:32]** which is a really cool thing so make  
**[15:34]** sure you select yes and press enter for  
**[15:37]** the question of whether you would like  
**[15:38]** to customize the default import alas I  
**[15:41]** want to select no here that is going to  
**[15:43]** default it to the at sign I'm going to  
**[15:45]** explain that when we do some imports in  
**[15:47]** the code uh if you know what you're  
**[15:49]** doing you can select yes and write your  
**[15:51]** own but I would highly suggest for the  
**[15:53]** sake of following this tutorial select  
**[15:55]** no so you have the same options as I do  
**[15:57]** great and this is going to start  
**[15:59]** installing the project so just sit down  
**[16:01]** relax and wait for it to  
**[16:03]** install great so now my packages have  
**[16:06]** been installed and I have the new  
**[16:09]** application ready so what you have to do  
**[16:11]** is go and find the folder where your app  
**[16:13]** has been installed so I'm going to click  
**[16:15]** open right here and I'm going to select  
**[16:17]** e-commerce dadmin because that is what I  
**[16:19]** named my folder so now that I'm inside  
**[16:22]** of my folder you can see that I have the  
**[16:24]** next 13 structure right here so far  
**[16:27]** nothing is different from your usual  
**[16:29]** next 13 configuration if you want to you  
**[16:31]** can already start the project and play  
**[16:33]** around but before I do that I'm going to  
**[16:35]** run this second command from the shat  
**[16:37]** cnii documentation so going to collapse  
**[16:40]** the sidebar I'm going to go back into my  
**[16:42]** terminal right here and I'm going to run  
**[16:44]** this command npx shat cn- at latest in  
**[16:48]** it so go ahead and run npx shat cn- UI  
**[16:52]** at latest in it like this and press  
**[16:55]** enter and now you see uh exactly what uh  
**[16:59]** is uh provided here in step three so we  
**[17:02]** have some questions here if you want you  
**[17:04]** can experiment with this I'm going to  
**[17:06]** keep the default options so you can  
**[17:08]** select the default style you can choose  
**[17:10]** New York with arrow keys or default I'm  
**[17:13]** going to choose default because that's  
**[17:14]** what I built the original project with  
**[17:16]** you can change the base color if you  
**[17:18]** want to so none of this really matters  
**[17:20]** uh but your project is going to look a  
**[17:22]** little bit different in mind if you  
**[17:23]** choose different options so I'm going to  
**[17:25]** select slate like this uh now it's  
**[17:27]** asking us where is your Global CSS file  
**[17:30]** and by default this is the correct uh  
**[17:32]** location uh if you're wondering what  
**[17:34]** file this is so it's referring to this  
**[17:36]** app folder global. CSS right here and  
**[17:39]** it's the same thing uh it prompted so  
**[17:41]** just you can press enter for that you  
**[17:43]** can see it selected appg global. CSS for  
**[17:46]** the question whether you want to use CSS  
**[17:48]** variables for colors I'm going to select  
**[17:50]** yes uh so the same thing as where is  
**[17:53]** your Global CSS it's now asking where is  
**[17:55]** your tailwind and that is at the root of  
**[17:57]** our project so we can just press uh yes  
**[18:00]** uh the import alas from components yes I  
**[18:02]** like that it's add/ components so make  
**[18:04]** sure that you also have the alas at uh  
**[18:07]** if you configure the project exactly as  
**[18:09]** I did you will have no problems with  
**[18:11]** this so you can just press enter and the  
**[18:13]** same thing for util just press uh enter  
**[18:15]** here as well it's asking us whether we  
**[18:17]** are using react server components we are  
**[18:19]** we are using the app router and we will  
**[18:21]** be working with them so select yes as  
**[18:23]** well uh and now it it's asking us to  
**[18:26]** confirm to write this configuration into  
**[18:28]** component Json file so write yes and  
**[18:32]** it's automatically uh going to uh start  
**[18:35]** installing great and now we have our  
**[18:38]** project ready so I'm going to go ahead  
**[18:40]** and write mpm run Dev like this and it's  
**[18:44]** going to fire up on Local Host 3000 so  
**[18:47]** right here my project uh should be  
**[18:50]** visible there we go so perhaps yours is  
**[18:52]** looking a little bit different my screen  
**[18:53]** is collapsed to mobile perfect now let's  
**[18:56]** go ahead and let's clean this up because  
**[18:58]** we don't need all of that so you can  
**[19:00]** keep the project running or you can shut  
**[19:01]** it down I'm actually going to shut it  
**[19:03]** down uh because I'm going to do some  
**[19:05]** changes which are probably going to mess  
**[19:06]** up hot reloading so I would recommend  
**[19:09]** you do the same uh shut down the  
**[19:11]** application for now and go back into the  
**[19:13]** sidebar here uh and first let's go ahead  
**[19:16]** and let's check out our page and our  
**[19:18]** layout great so what we have to clean  
**[19:21]** first is our page folder so in this main  
**[19:23]** home you can just go ahead and remove  
**[19:25]** everything inside great and just write a  
**[19:27]** paragraph which is going to say hello  
**[19:30]** admin  
**[19:32]** dashboard like this and you can remove  
**[19:34]** this import for image we are not going  
**[19:36]** to need it perfect for layout. DSX file  
**[19:40]** well pretty much everything can stay  
**[19:41]** here if you want you can change the  
**[19:43]** title to admin  
**[19:45]** dashboard and I'm just going to change  
**[19:47]** the description to the very same thing  
**[19:51]** great uh and now inside global. CSS uh  
**[19:55]** everything that you have here can  
**[19:57]** actually stay and should stay because  
**[19:58]** this has been modified uh by this shaten  
**[20:02]** UI command uh the only thing I'm going  
**[20:04]** to add is the height configuration so  
**[20:07]** I'm going to go into this global. CSS  
**[20:09]** right here and I'm going to write  
**[20:12]** HTML comma body and root like this and  
**[20:17]** I'm going to write height  
**[20:19]** 100% great and now that I have that uh  
**[20:23]** what I want to do is I want to organize  
**[20:25]** my app folder just a little bit so  
**[20:29]** I don't want to have uh my page. DSX  
**[20:32]** file in the root of my app folder  
**[20:35]** instead I'm going to do something called  
**[20:36]** route grouping so for that I've opened  
**[20:39]** this documentation official next3  
**[20:41]** documentation using the app router so uh  
**[20:45]** app uh sorry route grouping is used to  
**[20:48]** organize your pads and sorry not to  
**[20:50]** organize your pads but to organize your  
**[20:52]** components and your let's call them  
**[20:54]** little pages in the app without  
**[20:56]** affecting the URL because if you you  
**[20:58]** ever worked with next you know that  
**[21:00]** every folder that you create inside uh  
**[21:03]** the pages folder or now the app folder  
**[21:07]** is a route for itself so what if you  
**[21:09]** just want to organize your things in  
**[21:11]** folders and don't necessarily want to  
**[21:13]** create routes with that well you can do  
**[21:15]** that now using route grouping so what  
**[21:18]** I'm going to do is I'm going to create a  
**[21:20]** new folder and I'm going to call it root  
**[21:23]** like this and I'm GNA later in the app  
**[21:26]** I'm going to have two more folders like  
**[21:29]** this the other one is going to be called  
**[21:31]** the dashboard and the last one is going  
**[21:33]** to be called out so uh what's cool about  
**[21:36]** this uh folders right here is that they  
**[21:38]** do not affect the URL so no this is not  
**[21:41]** going to be slash root or something like  
**[21:43]** that no this is just a normal  
**[21:45]** organization folder uh but what's cool  
**[21:47]** about it is that each organizational uh  
**[21:50]** folder can have its own layout. JS in  
**[21:54]** our case TS which is really cool because  
**[21:57]** that's exactly what I want my root state  
**[21:59]** of the app is going to have one layout  
**[22:01]** my dashboard is going to have another  
**[22:03]** and my uh out folder is going to have a  
**[22:06]** completely different layout so that's  
**[22:07]** perfect for my case and all I'm going to  
**[22:09]** do here is create page. TSX inside and  
**[22:13]** you can just go to your old page. DSX  
**[22:16]** copy everything and just paste in this  
**[22:18]** new one and save and you can go ahead  
**[22:20]** and remove the old one like that and if  
**[22:23]** you're wondering what has changed now oh  
**[22:25]** absolutely nothing so you going go ahead  
**[22:28]** and actually run your project again so  
**[22:29]** I'm going to go to npm run Dev like this  
**[22:33]** go ahead and open  
**[22:35]** this and there we go it just says hello  
**[22:38]** admin dashboard so the fact that this  
**[22:41]** folder is called root has nothing to do  
**[22:43]** with the URL this is still the Slash the  
**[22:46]** root uh uh URL which is exactly what I  
**[22:50]** wanted uh perfect and now just to  
**[22:52]** demonstrate that we have added the shat  
**[22:54]** cnii properly let's play around let's  
**[22:57]** for example add a button component so I  
**[23:00]** would heavily recommend that whenever I  
**[23:02]** am looking at the documentation of shat  
**[23:04]** cnii you are doing the same thing  
**[23:06]** because while the majority of these  
**[23:08]** components can be added just by using  
**[23:10]** the command so you can just look at what  
**[23:12]** I do in my terminal and you're going to  
**[23:13]** get the same result there are specific  
**[23:17]** uh components which are not uh you  
**[23:20]** cannot add using a command for example  
**[23:22]** the form the form itself needs to be  
**[23:26]** added uh by uh sorry I'm going to find  
**[23:29]** it it's right  
**[23:31]** here uh I can't find it right now but  
**[23:35]** when we get to that I'll promise I'll  
**[23:37]** explain better uh so there are specific  
**[23:39]** things that we have to copy from here  
**[23:41]** and it's a large amount of code so I'm  
**[23:43]** not going to write it uh from scratch  
**[23:45]** because it simply doesn't make sense we  
**[23:47]** will not be using shaten in a way it's  
**[23:49]** supposed to be used so that's why I  
**[23:51]** recommend that whenever you uh you see  
**[23:53]** me using this documentation go ahead and  
**[23:55]** look at it yourself so go into the  
**[23:57]** button right here if you want you can  
**[23:59]** play around to see how it looks in New  
**[24:01]** York style how it looks in default style  
**[24:03]** and all we have to do to add it is run  
**[24:06]** this CLI command so I'm going to do that  
**[24:08]** again you don't have to shut down your  
**[24:10]** application but since I'm working with  
**[24:11]** one terminal and I just don't want to  
**[24:13]** open many of them I'm going to close it  
**[24:15]** right now so what I'm going to do is I'm  
**[24:17]** going to run this command npx sh- UI at  
**[24:21]** latest add button and just press enter  
**[24:25]** like that and now it's going to ask you  
**[24:27]** ready to install components and  
**[24:29]** dependencies proceed you can just press  
**[24:31]** Y which is going to mean yes and now  
**[24:34]** it's installing our button so I'm going  
**[24:36]** to show you what that did right now so  
**[24:38]** I'm going to run my project uh one more  
**[24:40]** time and I'm going to go in my sidebar  
**[24:43]** and let's take a look where is our  
**[24:44]** button so our button is located in the  
**[24:47]** new components folder UI button. DSX and  
**[24:52]** there we go this is our entire button  
**[24:54]** and everything you see here is  
**[24:56]** controlled using Tailwind CSS so if you  
**[24:58]** don't like it for any reason if you  
**[25:00]** think that it should be larger you can  
**[25:02]** increase the height if you think the  
**[25:04]** padding should be bigger you can change  
**[25:06]** the padding if you think the rounding  
**[25:08]** should be even more round you can  
**[25:10]** increase this to Exel instead of medium  
**[25:12]** if you don't like the size names you can  
**[25:15]** change that as well so this is our  
**[25:17]** entire fully uh accessible button  
**[25:21]** component so this is a much higher  
**[25:23]** quality component that it would have  
**[25:24]** been if we were building our own that's  
**[25:27]** why I really like this Library uh and  
**[25:29]** now I want to demonstrate how to use  
**[25:31]** this button which we just added so I'm  
**[25:34]** going to just refresh my admin dashboard  
**[25:36]** right here to ensure that it still says  
**[25:38]** hello admin dashboard I'm going to zoom  
**[25:39]** in a little bit just for you and what  
**[25:42]** I'm going to do is I'm going to add know  
**[25:44]** just create a small little structure  
**[25:46]** here so a div and I'm going to add a  
**[25:48]** button and you can see how my uh vs code  
**[25:51]** automatically autocompletes the import  
**[25:53]** so add/ components slui SL button like  
**[25:57]** this and important thing when adding  
**[26:00]** shat CN UI components is that all of  
**[26:02]** them are using the constant export so  
**[26:05]** you will Almost Never See export default  
**[26:08]** with uh buttons so you have to import  
**[26:11]** them like this because if you try and do  
**[26:14]** this uh you're going to get a different  
**[26:17]** result in fact you're going to get an  
**[26:18]** error so make sure you destructure the  
**[26:20]** button like that and you can just go  
**[26:23]** ahead and write for example clickmate  
**[26:25]** like this and there we go we have a nice  
**[26:27]** little button  
**[26:28]** uh so just to confirm that your Tailwind  
**[26:31]** is also working you can add a class name  
**[26:32]** to here and let's give it a padding of  
**[26:35]** four like this and there we go now it's  
**[26:37]** moved a little bit and you can play  
**[26:39]** around with let's say size of this so  
**[26:41]** let's give it a size of small like this  
**[26:44]** and now it's a little bit smaller let's  
**[26:45]** give it a size of Icon and now uh you  
**[26:48]** can see that it's supposed to take an  
**[26:49]** icon so it looks kind of weird uh you  
**[26:51]** can basically play around I'm going to  
**[26:53]** give it a default size and let's change  
**[26:55]** the variant for example so the variant  
**[26:57]** will also Al autocomplete uh let's say  
**[27:00]** how destructive looks so we are going to  
**[27:01]** use destructive for example for deleting  
**[27:04]** our stuff for deleting uh images for  
**[27:06]** deleting products a bunch of stuff like  
**[27:09]** that uh and you can also play with link  
**[27:11]** outline I think it's a very very cool  
**[27:14]** project definitely worth exploring and I  
**[27:16]** hope this becomes a standard of  
**[27:18]** developing in the future because I feel  
**[27:20]** like it's much better quality that we  
**[27:22]** have all of the components we're using  
**[27:24]** inside of our structure rather than  
**[27:26]** having it in a random and PM library  
**[27:29]** inside of our node modules where we have  
**[27:31]** no access to it great so you've  
**[27:33]** successfully set up uh your next 13  
**[27:36]** project for the admin dashboard and in  
**[27:38]** The Following part of this tutorial we  
**[27:40]** are going to implement uh a very simple  
**[27:43]** and very quick authentication using  
**[27:48]** clerk so let's continue and let's add  
**[27:51]** the authentication for our admin  
**[27:53]** dashboard in order to do that we are  
**[27:56]** going to use clerk Authentication  
**[27:58]** so I have their website right here you  
**[28:01]** can either use the link in the  
**[28:02]** description or you can Google clerk  
**[28:04]** authentication so let's go into clerk  
**[28:06]** right here and let's find our sign in  
**[28:09]** button so if you already have an account  
**[28:12]** you can log in if you don't you can  
**[28:13]** click sign up so I'm quickly going to  
**[28:16]** finish this using uh my email so after  
**[28:20]** you logged in you're going to get  
**[28:21]** greeted with a similar screen so I'm  
**[28:24]** going to add my application name here  
**[28:26]** called e-commerce Das admin like this if  
**[28:29]** you want to you can play around you can  
**[28:31]** add phone number username Facebook Apple  
**[28:34]** but I'm going to leave it as it is so  
**[28:35]** I'm going to leave email address and  
**[28:37]** Google and you also have 19 more so I  
**[28:39]** think this is a great great package and  
**[28:42]** now let's just click create application  
**[28:44]** right here great now that you have this  
**[28:47]** uh you can select what you're working  
**[28:49]** with in our case this is nextjs so we  
**[28:52]** can just continue and follow and add  
**[28:55]** these environment variables to our  
**[28:56]** product but before we to that let's  
**[28:59]** actually create our environment file so  
**[29:01]** I'm going to collapse everything here  
**[29:03]** and I'm going to create a new file  
**[29:05]** called do environment like this and by  
**[29:08]** default this is going to get committed  
**[29:10]** to our project which is not something we  
**[29:12]** want so in order to fix this what we  
**[29:15]** have to do is we have to add it to G  
**[29:17]** ignore so let's go into ourg ignore file  
**[29:20]** right here and just below environment  
**[29:23]** local at environment like this and then  
**[29:26]** you can see that your in file  
**[29:29]** environment file will be grade out  
**[29:31]** meaning it will not be committed this is  
**[29:33]** very important you never want to commit  
**[29:35]** your secrets to your GitHub repository  
**[29:38]** great and now you can feel free to just  
**[29:41]** copy this entire thing you can see this  
**[29:43]** is hidden so you can just or maybe you  
**[29:44]** can but I'm going to use this copy  
**[29:46]** button right here and I'm going to paste  
**[29:49]** it here and you can see how that added  
**[29:51]** the next public clerk publishable key  
**[29:53]** and clerk secret key perfect and then in  
**[29:57]** order to continue what you have to do is  
**[29:58]** click here continue IND docs and that is  
**[30:01]** going to open uh the documentation uh  
**[30:04]** for clerk perfect so first things first  
**[30:06]** let's go ahead and let's run this npm  
**[30:09]** install at clerk nextjs so I'm going to  
**[30:12]** go ahead in my terminal right here I'm  
**[30:15]** going to shut down my application I  
**[30:17]** suggest you do the same because we're  
**[30:18]** going to have to add some middle vers  
**[30:19]** and stuff like that so go ahead and  
**[30:22]** install that and wait a couple of  
**[30:25]** seconds great so now that this  
**[30:27]** installation is done let's take a look  
**[30:29]** at what else we have to do so we already  
**[30:31]** added our environment keys so we can  
**[30:33]** skip this part but now what we have to  
**[30:35]** do is we have to mount the clerk  
**[30:37]** provider and one thing I absolutely love  
**[30:40]** about clerk is that it offers both  
**[30:42]** configuration for app router and for  
**[30:45]** Pages this is very rare to see about  
**[30:47]** third party librar supporting the newest  
**[30:49]** app router so that's why I like this  
**[30:51]** very much because it gives me confidence  
**[30:53]** that it's going to work in our project  
**[30:55]** great so before I run the app what I'm  
**[30:58]** going to do is I'm going to go into my  
**[30:59]** app folder and I'm going to select  
**[31:01]** layout. DSX right here and I'm going to  
**[31:04]** import clerk Provider from at clerk  
**[31:07]** nextjs so the package we just installed  
**[31:10]** so go ahead and import clerk Provider  
**[31:13]** from at clerk nextjs like this and what  
**[31:17]** you have to do is you have to wrap the  
**[31:19]** entire app so clerk  
**[31:21]** provider like this wrap the entire  
**[31:25]** application inside the app perfect  
**[31:28]** just like that let's take a look at what  
**[31:31]** we have to do next so it's telling us to  
**[31:34]** add a middleware which is exactly what  
**[31:36]** we are going to do so make sure you are  
**[31:38]** on this page right here uh I will leave  
**[31:41]** a link in the description if you want to  
**[31:44]** you can Google clerk  
**[31:45]** authentication  
**[31:47]** nextjs and you're going to find it right  
**[31:49]** here get started so just make sure you  
**[31:52]** are using the same documentation that I  
**[31:54]** am or if you clicked here continueing  
**[31:56]** docs and you have nextjs selection  
**[31:58]** make sure you're looking at the same  
**[31:59]** thing I am uh now we have to create this  
**[32:02]** middleware dots file so go into your  
**[32:04]** project collapse everything and create a  
**[32:06]** new file at the root of your project if  
**[32:09]** you're using Source you might need to  
**[32:10]** put it inside the source folder that's  
**[32:12]** why I said that you configure the  
**[32:14]** application the same way I am because  
**[32:15]** things are a little bit different if you  
**[32:18]** did everything the same so far as I did  
**[32:20]** no problem just create a new file called  
**[32:22]** middleware dots like this and we're  
**[32:26]** going to go ahead and copy everything  
**[32:27]** everything that is inside and paste it  
**[32:29]** here so I'm going to import out  
**[32:31]** middleware I'm going to export default  
**[32:33]** out middleware and I have a config this  
**[32:35]** is a config uh in what I for my  
**[32:39]** understanding this is a specific config  
**[32:41]** uh needed for the clerk authentication I  
**[32:43]** know when we write our own matchers  
**[32:45]** using next out it can look a little bit  
**[32:47]** different so I'm assuming that this is  
**[32:50]** uh specifically needed for clerk uh  
**[32:53]** great and what we have to do now is we  
**[32:56]** have to build our sign up and sign in  
**[32:59]** pages so the way I'm going to do that  
**[33:02]** before I run the application uh I'm  
**[33:04]** going to organize that into my uh into  
**[33:08]** our uh R Group the same way I did with  
**[33:10]** root so I'm going to create a new folder  
**[33:12]** called Al like this perfect and this out  
**[33:16]** is going to have its routes so go ahead  
**[33:19]** and write routes so this is another  
**[33:22]** organizational folder because inside out  
**[33:25]** I'm also going to have a separate layout  
**[33:27]** later on the project so I just want to  
**[33:29]** create another organization just so we  
**[33:31]** practice uh how to organize our files a  
**[33:34]** little bit better and inside of here we  
**[33:37]** have to follow this exact structure of  
**[33:39]** creating a page so go ahead and create a  
**[33:42]** new folder called sign Dash up like this  
**[33:47]** and inside of that you're going to  
**[33:49]** create another folder but this time it's  
**[33:52]** going to be in double square brackets  
**[33:55]** like this so make sure it's double  
**[33:57]** square brackets  
**[33:58]** and spread sign whoops sign Dash up  
**[34:03]** inside like this so this is another  
**[34:05]** convention in next 13 which will allow  
**[34:09]** clerk to have all the routes it needs to  
**[34:12]** handle the authentication in our project  
**[34:14]** if you accidentally misspell this if you  
**[34:17]** miss a DOT or if you miss a square  
**[34:19]** bracket it is not going to activate the  
**[34:21]** convention that clerk is expecting so be  
**[34:24]** very careful that you write this exactly  
**[34:26]** as the reccommendation says say exactly  
**[34:28]** as I have it in my project right here  
**[34:31]** and now finally inside of that we can  
**[34:33]** create a new file and we can name it  
**[34:36]** page. DSX great and inside of that you  
**[34:40]** can actually just copy this entire thing  
**[34:43]** and paste it here so import sign up from  
**[34:45]** at clerk nextjs export default function  
**[34:49]** page and return the sign up like this  
**[34:53]** perfect and you can just save the file  
**[34:55]** and now we are going to do the very same  
**[34:58]** thing for sign in so you can just copy  
**[35:00]** this route paste it inside the routes so  
**[35:03]** now you have sign up and sign up copy  
**[35:05]** and just rename this sign in like this  
**[35:09]** and very important inside of that new  
**[35:11]** folder also rename sign dashin right  
**[35:14]** here so like this sign in great and now  
**[35:18]** go inside this page. DSX right here and  
**[35:22]** what you're going to do is you're going  
**[35:24]** to copy uh this signin option right here  
**[35:27]** so instead of sign up copy this and  
**[35:31]** paste it like this perfect so let me  
**[35:34]** just see uh why do I have this error  
**[35:36]** perhaps I made a mistake here or is it  
**[35:39]** just a visual studio code error if you  
**[35:41]** don't have it perhaps everything is fine  
**[35:44]** maybe just some cach in my project I  
**[35:46]** have a feeling like everything is fine  
**[35:48]** and it was just a cash error great so  
**[35:50]** the shortcut I did to open and refresh  
**[35:53]** my visual studio code I am on a Macbook  
**[35:55]** so I'm using command shift and letter P  
**[35:58]** and all I have to type is reload uh  
**[36:01]** window and that is going to serve as a  
**[36:03]** refresh of my visual studio code without  
**[36:05]** the need of me shutting it down if you  
**[36:07]** are on PC perhaps it's going to be  
**[36:09]** control shift p uh if you're interested  
**[36:12]** in how I did that great and now that we  
**[36:15]** have this last thing we have to do is we  
**[36:17]** have to add some more environment  
**[36:20]** variables so scroll down and look at  
**[36:22]** this environment variables that we have  
**[36:23]** to add click copy go back into your  
**[36:26]** environment file like this and you can  
**[36:29]** just paste them right here so make sure  
**[36:32]** that this if if by any chance you can  
**[36:34]** rename this you don't have to have it  
**[36:37]** sign in and sign in you can name it  
**[36:39]** login and login register and register  
**[36:41]** just make sure it matches this  
**[36:44]** environment variables uh what I  
**[36:46]** recommend of course is that you follow  
**[36:48]** exactly what I'm doing and then at the  
**[36:50]** end of the project modify it as much as  
**[36:51]** you want and I highly recommend you do  
**[36:53]** so because that is the best way to learn  
**[36:55]** break stuff and then fix it  
**[36:58]** uh great and now that we have that uh we  
**[37:00]** can actually go ahead and try and run  
**[37:02]** our application and let's see what we  
**[37:04]** have let's see if we are missing  
**[37:06]** something let's see if this is enough  
**[37:08]** configuration for us to see our login  
**[37:10]** screen so if I'm not mistaken uh when I  
**[37:14]** refresh this Local Host I should no  
**[37:15]** longer see this click me but instead I  
**[37:18]** should be uh redirected to the signin  
**[37:22]** page so let's see yes I am correct so  
**[37:24]** I'm redirected uh to my signin page page  
**[37:28]** right here  
**[37:30]** perfect but something's missing I really  
**[37:33]** wish that this big model was centered in  
**[37:36]** my project so there are several ways I  
**[37:39]** can do that if I want to I can go into  
**[37:41]** my app folder I can go into the out I  
**[37:44]** can go into these individual pages and  
**[37:46]** wrap this into a div and use flexbox to  
**[37:49]** center it or you can remember what I  
**[37:52]** said in the beginning and that is that  
**[37:54]** each of these grouping folders can have  
**[37:57]** its own layout which is going to reflect  
**[37:59]** all of the routes inside of that group  
**[38:02]** so that is exactly what I'm going to do  
**[38:04]** now so inside of my out I'm going to  
**[38:07]** create a new file called layout. DSX  
**[38:11]** like this and yes now I have an error  
**[38:13]** because next3 expects layout to return  
**[38:16]** something but ours is empty so that's  
**[38:18]** why I have this error right here so  
**[38:20]** let's go ahead and write export default  
**[38:23]** function out  
**[38:26]** layout it's going to accept children and  
**[38:29]** the prop of the children is going to be  
**[38:33]** react. react node like this perfect and  
**[38:37]** just open this function and return a div  
**[38:40]** which is going to render the children  
**[38:42]** and now if I refresh nothing much has  
**[38:45]** changed but the error did go away and  
**[38:47]** now we have this div which we can add  
**[38:50]** any styling to and it's going to be  
**[38:52]** reflected to all of the routes inside of  
**[38:54]** our out uh folder so let's go ahead not  
**[38:57]** class name Flex items D  
**[39:01]** Center Justified D Center h- full and w-  
**[39:06]** full like this perhaps we don't need w-  
**[39:08]** full yeah we don't let's not add classes  
**[39:11]** we don't need great and now our app is  
**[39:14]** officially uh centered and let's see if  
**[39:17]** I click on sign up for example I'm  
**[39:19]** redirected to sign up but it's also  
**[39:22]** centered so this is how I reused my  
**[39:24]** layout throughout the entire out page  
**[39:27]** perfect great and now let's let's go  
**[39:30]** ahead let's try and log in with Google  
**[39:32]** so I'm going to click continue with  
**[39:34]** Google and I'm going to see uh if I have  
**[39:37]** uh yeah so I only have one account in my  
**[39:39]** Google so it automatically selected that  
**[39:41]** that account if you have multiple  
**[39:43]** accounts in Google it's probably going  
**[39:44]** to show you the page from Google where  
**[39:46]** you can select which account you want to  
**[39:48]** use to log in perfect so our  
**[39:51]** authentication is officially working uh  
**[39:54]** before we continue let's just quickly go  
**[39:57]** into the root folder in page. DSX and  
**[40:00]** let's change this uh just a little bit  
**[40:02]** so I don't want it uh to be called uh  
**[40:05]** home instead I want it to be called uh  
**[40:08]** setup page so I'm going to write const  
**[40:11]** setup page like this it's not important  
**[40:14]** but I just kind of want to uh name my  
**[40:18]** pages to be a bit more logical like this  
**[40:21]** and remember with Pages you have to  
**[40:24]** export default same thing with layout so  
**[40:26]** export default setup page if you want to  
**[40:30]** you can also name it root page and we  
**[40:33]** don't need this button so I can just  
**[40:35]** remove it and instead I'm going to write  
**[40:37]** this is a  
**[40:39]** protected route like this and I just  
**[40:42]** want to show you one cool thing so  
**[40:44]** obviously we're logged in because if we  
**[40:47]** weren't we would be redirected to the  
**[40:49]** signup page using clerk but let me show  
**[40:52]** you a cool little component that clerk  
**[40:55]** has it has a lot of cool components but  
**[40:57]** this is a very cool one called user  
**[40:58]** button so go into the documentation uh  
**[41:02]** or you don't have to but I would highly  
**[41:03]** prefer that you do so you can read  
**[41:05]** things yourself and you can experiment  
**[41:06]** yourself if you want to and let's go  
**[41:08]** ahead and see how we can use this user  
**[41:11]** button right here so what I'm going to  
**[41:14]** do is I'm going to just add uh let me  
**[41:17]** just find it this user button right here  
**[41:20]** so inside of this protected route I'm  
**[41:21]** going to write user button like this and  
**[41:24]** I'm going to import that from at clerk  
**[41:27]** SL nextjs and I'm going to write after  
**[41:30]** sign out URL is going to be equal uh to  
**[41:34]** slash like this if you don't write this  
**[41:37]** after you log out you're going to be  
**[41:38]** redirected to clerk page if I'm not  
**[41:40]** mistaken which is not the greatest uh  
**[41:42]** developer and user experience so make  
**[41:45]** sure you add this prop uh it is after  
**[41:47]** all written right here into  
**[41:48]** documentation and there we go you can  
**[41:50]** see my little icon right here you can  
**[41:52]** see the email I used to log in and I can  
**[41:54]** also manage my account you see how easy  
**[41:57]** we just added the authentication in 15  
**[41:59]** minutes we created a worldclass  
**[42:02]** authentication thanks to clerk now I  
**[42:05]** understand if some people have a concern  
**[42:07]** with Outsourcing the authentication  
**[42:09]** database to a thirdparty company uh  
**[42:12]** first of all I want to express I have  
**[42:14]** full belief in clerk clerk is gaining  
**[42:17]** traction for a reason it's getting  
**[42:19]** funding for a reason and it's being  
**[42:21]** recommended uh to use with next1 13 with  
**[42:24]** versal with a lot of new and upcoming  
**[42:26]** projects  
**[42:27]** and I truly love how easy it is to work  
**[42:30]** with this but if for any reason you are  
**[42:34]** uh concerned uh by the fact that you  
**[42:37]** don't own this database entirely and you  
**[42:40]** want to build your own authentication I  
**[42:42]** have a lot of tutorials on my channel  
**[42:45]** like Netflix clone Airbnb clone  
**[42:47]** messenger clone and Twitter clone where  
**[42:49]** we all build our own authentication from  
**[42:52]** scratch but for this project that would  
**[42:54]** take at least a couple of hours so clerk  
**[42:57]** officially saved us I don't know how  
**[42:59]** many hours building this uh and we can  
**[43:02]** now completely focus on building this  
**[43:04]** amazing admin dashboard that I have  
**[43:05]** prepared for you so in the next part uh  
**[43:08]** we're going to work a bit more with  
**[43:11]** organizing our routes we're going to  
**[43:12]** create a new one called dashboard and we  
**[43:15]** are going to add our navigation bar and  
**[43:17]** we are going to then connect Prisma and  
**[43:20]** Planet scale and we are slowly going to  
**[43:23]** create our first entities and entries  
**[43:25]** into the database  
**[43:28]** let's continue and let's create the  
**[43:30]** first model of our admin dashboard this  
**[43:34]** model is going to be used to create a  
**[43:36]** new store and it's also going to be  
**[43:39]** triggered if we log in into our admin  
**[43:41]** dashboard and there is no store created  
**[43:45]** or if we want to create additional  
**[43:49]** stores I am of course talking about this  
**[43:52]** model right here so this is what it's  
**[43:54]** going to look like and you will not able  
**[43:57]** to close it until you create a new store  
**[44:00]** like this and then you will be able to  
**[44:02]** open it again when you click create  
**[44:04]** store but we're going to create the  
**[44:06]** navigation and uh the actual component  
**[44:10]** called combo box later for now we're  
**[44:12]** going to focus on just this model so in  
**[44:15]** order to do that I want you to go to  
**[44:18]** shaten UI documentation and find the  
**[44:21]** dialogue component it's right here under  
**[44:23]** the letter D along with data table data  
**[44:26]** picker and drop down menu so let's go  
**[44:28]** ahead and let's run this command npx  
**[44:31]** shat cn- UI at latest add dialogue so  
**[44:35]** when you click copy from shet CN UI you  
**[44:37]** can choose npm yarn or pnpm I'm working  
**[44:41]** with npm so I would suggest that you use  
**[44:43]** the same command great I'm going to go  
**[44:45]** ahead and uh shut down my application  
**[44:49]** and I'm going to run this command so npx  
**[44:51]** shat cn- UI at latest add dialogue and  
**[44:56]** press enter like  
**[44:57]** this and just press yes for this and  
**[45:00]** it's going to install the dialogue in uh  
**[45:03]** your project so let's just wait a couple  
**[45:06]** of seconds for that to finish and there  
**[45:10]** we go it's right here and you can go  
**[45:11]** ahead and npm run Dev your project again  
**[45:14]** and just  
**[45:15]** refresh so you ensure that the project  
**[45:18]** is running and you can collapse the  
**[45:20]** terminal now great and where is our uh  
**[45:24]** dialog component well the same place  
**[45:26]** where where our button is inside  
**[45:28]** components folder UI folder dialogue.  
**[45:31]** DSX right here and you can see that it  
**[45:34]** is not exactly uh what you might expect  
**[45:37]** it's not a component uh like just  
**[45:39]** dialogue and then we put what we want  
**[45:41]** inside instead no it gives this headless  
**[45:43]** UI so we can build our own skeleton of  
**[45:46]** the Avatar but it has some pretty cool  
**[45:48]** Styles but since we are going to have uh  
**[45:52]** maybe you will want to have multiple  
**[45:53]** models in your component uh sorry in  
**[45:56]** your project we're going to create a new  
**[45:58]** file called model. DSX and this model is  
**[46:02]** going to uh standardize the use of this  
**[46:05]** dialogue components so let's go ahead  
**[46:08]** and first let's mark this as use client  
**[46:10]** because we're going to add some  
**[46:12]** interactivity uh to this component right  
**[46:14]** here now let's fight the interface uh  
**[46:17]** it's going to be called Model props like  
**[46:19]** this it's going to have a title which is  
**[46:21]** a type of string description which is a  
**[46:24]** type of string as well is open which is  
**[46:26]** a  
**[46:27]** Boolean it's going to have an onclose  
**[46:30]** function which you can describe as just  
**[46:32]** an empty void like this and it's going  
**[46:34]** to have  
**[46:36]** children optional of course which is  
**[46:39]** react. react node uh I I said optional  
**[46:43]** of course because I know what I expect  
**[46:45]** in my models it's not a practice or  
**[46:47]** something if you think that's what I  
**[46:48]** meant my my mistake great and now let's  
**[46:51]** actually go ahead and write  
**[46:54]** export H model react. FC and let's give  
**[46:59]** it  
**[47:00]** um model props like this and then you  
**[47:04]** can go ahead and open this like that and  
**[47:08]** let's go ahead and just extract our  
**[47:10]** props so title description is open on  
**[47:14]** close and children like that perfect and  
**[47:18]** now inside of this uh let's write our on  
**[47:21]** change function which we're going to  
**[47:23]** append to Shaden UI dialogue component  
**[47:27]** so const on change is going to accept an  
**[47:29]** open prop which accepts a  
**[47:32]** bullion how do I know that it accepts  
**[47:34]** this well I'm going to show you that in  
**[47:35]** a second when we add the dialogue  
**[47:37]** component so open this Arrow function if  
**[47:41]** it's not open sorry if open like  
**[47:45]** this on close like that so very very  
**[47:49]** simple function basically our own change  
**[47:52]** is going to accept this prop code open  
**[47:54]** which can either be true or false and if  
**[47:57]** we detect this exact State we are going  
**[47:59]** to trigger on close now let's go ahead  
**[48:02]** and let's return our  
**[48:05]** dialogue which you can import uh make  
**[48:09]** sure you don't accidentally import it  
**[48:10]** from radex UI make sure you import it  
**[48:13]** from dot SL dialogue so it's from this  
**[48:17]** dialogue component right here be very  
**[48:20]** careful when importing shat cnii  
**[48:22]** components because underlying uh package  
**[48:25]** which shat nuui uses is radic so they  
**[48:30]** are named exactly the same there is a  
**[48:32]** dialogue inside radic Library which you  
**[48:35]** have installed because shaten in it  
**[48:38]** installed it and there is also a  
**[48:40]** dialogue inside of our UI library and  
**[48:43]** that is the one we want to use because  
**[48:45]** radic dialogue does not have the styles  
**[48:48]** that shaten provides great so now that  
**[48:51]** we have  
**[48:52]** this uh I'm just going to go ahead uh  
**[48:56]** and add  
**[48:57]** a carrot here I think I switched my  
**[49:00]** keyboard layout so just a second let me  
**[49:02]** fix that all right so write the dialogue  
**[49:05]** like this my apologies I I pressed the  
**[49:07]** shortcut which changed the layout of my  
**[49:09]** keyboard great and let's give this some  
**[49:11]** props so open is going to be is open and  
**[49:14]** on change sorry on open change is going  
**[49:17]** to be on change so this is how I know  
**[49:20]** that on change will receive the open  
**[49:22]** Boolean because if you hover right here  
**[49:25]** on open change  
**[49:27]** uh provides uh the open Boolean right  
**[49:30]** here so that's how I know what to expect  
**[49:32]** here great inside of that I'm going to  
**[49:34]** open dialogue content so dialog content  
**[49:38]** like this again you can see that it  
**[49:40]** offers me to import from radic I don't  
**[49:42]** want to import it from radx I'm  
**[49:43]** importing it from do/ dialog like this  
**[49:47]** inside of that same thing with dialog  
**[49:51]** header and inside of that let's write  
**[49:53]** the dialogue title like this and inside  
**[49:57]** of this dialog title we are going to  
**[49:59]** render the title like this perfect and  
**[50:02]** now inside the dialog header as well  
**[50:04]** we're going to render dialog  
**[50:07]** description and inside description like  
**[50:11]** this perfect and just below the dialog  
**[50:13]** header we're going to open another div  
**[50:16]** and render the children so that is going  
**[50:18]** to be the content of everything else  
**[50:20]** inside of our model that we want to put  
**[50:23]** there perfect and one thing I want to do  
**[50:26]** oh see I made a  
**[50:28]** mistake I just want to bring your  
**[50:30]** attention to this so I added two imports  
**[50:33]** from radic UI because I rely on vs code  
**[50:36]** to automatically import stuff from me  
**[50:38]** but all of these have to be imported  
**[50:41]** from do/ dialog so I'm going to remove  
**[50:44]** this so you can see which components I  
**[50:45]** added and now I'm going to add them  
**[50:47]** again but I'm going to use do/ dialogue  
**[50:51]** so I don't make the mistake so dialogue  
**[50:53]** description from do/ dialogue like this  
**[50:57]** perfect and I'm just going to collapse  
**[50:59]** so you can see uh in one line right here  
**[51:02]** and also one practice that I want you to  
**[51:05]** follow because I honestly think it's a  
**[51:07]** good thing to follow I don't want to use  
**[51:08]** do slash I want to use uh the alas so at  
**[51:12]** uh my apologies I changed my keyboard  
**[51:14]** layout  
**[51:16]** again so go ahead and write add sign  
**[51:18]** slash  
**[51:20]** components  
**[51:21]** slui like this so it is the same thing  
**[51:24]** at using do/ dial L but instead we're  
**[51:28]** using uh the add sign perfect so now  
**[51:31]** that we have this we can go ahead and  
**[51:34]** try reusing this uh inside uh root page  
**[51:38]** for example so let's go into our app  
**[51:41]** folder into root page. DSX right here  
**[51:44]** and let's mark this as use client  
**[51:46]** because model is a client component so  
**[51:48]** instead of this user button which we're  
**[51:50]** not going to need right here let's add  
**[51:52]** our model which you can import from at/  
**[51:54]** components slui model like this and  
**[51:59]** inside I'm going to render my children  
**[52:01]** like this I'm going to give it an is  
**[52:02]** open of true so writing it like this or  
**[52:06]** writing it just like this is the same  
**[52:08]** thing and on close it's just going to be  
**[52:11]** an empty function like that uh and we  
**[52:14]** also need a title and description so  
**[52:16]** title is going to be test and  
**[52:18]** description is going to be test  
**[52:20]** description like this and there we go  
**[52:23]** you can see that on my page right here I  
**[52:25]** now have a working model of course  
**[52:28]** nothing happens if I try to close it  
**[52:30]** because I did not add any Dynamic  
**[52:32]** Boolean to this is open instead uh I  
**[52:35]** just hardcoded it to is open perfect and  
**[52:38]** now instead of writing it like this  
**[52:40]** we're going to add a library called  
**[52:41]** twoand and we're going to use that as a  
**[52:45]** global State Management uh which is  
**[52:47]** going to control whether our model is  
**[52:49]** opened or not so let's go ahead uh and  
**[52:52]** let's write that so head into your  
**[52:55]** terminal right here I'm going to shut  
**[52:58]** down my application and I'm going to  
**[52:59]** write mpm install to stand like this so  
**[53:03]** wait a couple of seconds for this to  
**[53:05]** install great and now go ahead and run  
**[53:07]** mpm run Dev again and refresh your  
**[53:10]** application so your hot reload is up to  
**[53:13]** date because when you shut down your  
**[53:15]** application and then just expect it to  
**[53:17]** work again it's not going to Great uh  
**[53:20]** and now what I'm going to do is I'm  
**[53:22]** going to go and create a new folder in  
**[53:24]** the root of my application  
**[53:27]** and it's going to be called uh hooks  
**[53:30]** like this so let me just write hooks  
**[53:33]** like that and inside I'm going to create  
**[53:36]** a new file  
**[53:38]** called use- store- mod. DSX like this  
**[53:44]** perfect now go ahead and write import  
**[53:47]** create from suent like this now let's  
**[53:52]** create the interface so interface use  
**[53:55]** store model store or maybe interface is  
**[53:58]** a better way to uh explain what this is  
**[54:02]** is open it's going to be a Boolean on  
**[54:05]** open is going to be a function and on  
**[54:09]** close is going to be an empty function  
**[54:12]** as well uh like this yes in typescript  
**[54:15]** you can either use semicolons or commas  
**[54:17]** so let's be consistent and I'm just  
**[54:19]** going to name this store I know it kind  
**[54:21]** of looks weird but this store and this  
**[54:25]** store is not the same thing and I'm  
**[54:27]** going to reuse Sy a couple of times in  
**[54:29]** the project and I'm going to use the  
**[54:30]** same uh suffix store so I just want to  
**[54:33]** be consistent with that I know it looks  
**[54:35]** a little bit weird but it's going to  
**[54:36]** make sense when you see the other uh  
**[54:38]** states which we're going to have and now  
**[54:40]** let's just add export cons use store  
**[54:43]** model is equal to create and go ahead  
**[54:46]** and open pointy brackets and write use  
**[54:48]** store model store like that go ahead and  
**[54:52]** open a parenthesis like this open  
**[54:54]** another parenthesis and extract set from  
**[54:57]** that fire an arrow function and go ahead  
**[55:01]** and return an immediate object like this  
**[55:03]** great and now in here we have to assign  
**[55:06]** the default values so is open is going  
**[55:08]** to be false and on open is going to be a  
**[55:13]** function which calls the set which we  
**[55:15]** extracted and sets is open to True like  
**[55:19]** this and next we're going to have on  
**[55:22]** close which is going to call uh set is  
**[55:26]** open to false like  
**[55:29]** this and now let me just see uh what  
**[55:32]** kind of error I have here uh why exactly  
**[55:35]** am I getting here so first things first  
**[55:37]** what I'm going to do is I'm going to  
**[55:38]** refresh my visual studio code perhaps  
**[55:40]** I'm not seeing the error it's still here  
**[55:43]** so obviously uh I'm doing something  
**[55:45]** wrong let's just check for a second what  
**[55:48]** that  
**[55:49]** is the issue is in my configuration of  
**[55:52]** the interface so I return an empty  
**[55:55]** object and my error is saying that the  
**[55:58]** type of void is not assignable to type  
**[56:00]** empty object so that is a mistake I made  
**[56:02]** so instead of this empty object what I  
**[56:04]** wanted to write was void like this my  
**[56:07]** mistake great now our uh store is ready  
**[56:12]** and what we can create now is a store  
**[56:14]** model so let's go ahead and let's go  
**[56:17]** into components and outside of the UI  
**[56:20]** folder I'm going to create a new folder  
**[56:22]** called models like this so we're going  
**[56:25]** to have some reusable models inside go  
**[56:27]** ahead and create a new model called  
**[56:30]** store- model. DSX like this perfect  
**[56:34]** first things first let's mark this as  
**[56:35]** use client like that and what I'm going  
**[56:38]** to do now is I'm just going to export  
**[56:40]** const store model like this it's not  
**[56:44]** going to accept any props and I'm going  
**[56:46]** to return our actual model component  
**[56:48]** from do/ UI model like this inside all  
**[56:53]** I'm going to write for now is future uh  
**[56:56]** uh create store form like this let's  
**[57:00]** give it the title of create store let's  
**[57:03]** give it a description of add a new store  
**[57:06]** to manage products and categories or you  
**[57:10]** can write whatever you want and is open  
**[57:14]** for now it's going to be false and on  
**[57:16]** closed for now it's going to be an empty  
**[57:19]** Arrow function like this so now let's  
**[57:22]** add two done to the mix so we can  
**[57:24]** actually control whether our store is  
**[57:26]** opened or closed so go ahead and write  
**[57:29]** con store model is equal use store uh  
**[57:33]** use store model from at/ hooks use-  
**[57:36]** store- model like that  
**[57:40]** perfect and so you can see I made an  
**[57:42]** obvious mistake here so I opened uh the  
**[57:46]** function right here but I forgot to wrap  
**[57:48]** this entire thing in a return make sure  
**[57:50]** you wrap your entire model in return my  
**[57:53]** mistake great  
**[57:56]** all right and now that we have this  
**[57:57]** store model right here what I'm going to  
**[57:59]** do is I'm going to use its values to  
**[58:01]** control that is open and onclose so is  
**[58:03]** open is going to be store model do is  
**[58:06]** open like this and on close is going to  
**[58:09]** be store model do on close like that so  
**[58:14]** perfect now that we have this first  
**[58:16]** thing I want to correct this so again I  
**[58:18]** don't want to use dot dots I want to be  
**[58:20]** consistent throughout my entire project  
**[58:21]** and I'm going to write at/ components  
**[58:24]** slui model like this I feel much better  
**[58:28]** uh when it's consistent perfect and now  
**[58:30]** what I have to do is a model provider  
**[58:33]** because I want to add this to the layout  
**[58:35]** of my application I want this model to  
**[58:38]** be available throughout my application I  
**[58:40]** don't care whether I trigger it from the  
**[58:43]** products page or the navigation bar or  
**[58:46]** from a completely different uh route  
**[58:49]** organization here so that's what I want  
**[58:50]** to achieve with this so in order to do  
**[58:53]** that I have to create something called a  
**[58:55]** provider so I'm going to create a new  
**[58:57]** folder in the root of my application  
**[58:59]** called providers you could technically  
**[59:02]** categorize those as components as well  
**[59:04]** but I want to separate it even more in a  
**[59:07]** completely different folder and inside  
**[59:09]** I'm going to create a new file called  
**[59:11]** model- provider D DSX like this let's  
**[59:16]** mark this as use  
**[59:17]** client let's import use effect and use  
**[59:22]** state from react like this  
**[59:26]** perfect and now let's write export const  
**[59:28]** model  
**[59:30]** provider like this let's write uh  
**[59:33]** something called uh um well let me just  
**[59:37]** write it out and then I'll explain what  
**[59:39]** it does so go ahead and write a state  
**[59:41]** called is mounted uh with an option set  
**[59:44]** is mounted as well from use State and  
**[59:48]** default value is going to be false now  
**[59:50]** we're going to write and use effect life  
**[59:52]** cycle like this  
**[59:57]** and inside I'm going to write set is  
**[59:59]** mounted to be true so very simple use  
**[1:00:02]** effect like this don't forget to put the  
**[1:00:04]** dependency array here and now I'm going  
**[1:00:06]** to write an if Clause so if it's not  
**[1:00:08]** mounted in that case we're going to  
**[1:00:11]** return  
**[1:00:14]** null whoops let me just fix this like  
**[1:00:17]** that so what exactly does this do well  
**[1:00:21]** we're going to add this model provider  
**[1:00:23]** inside of our app folder inside layout.  
**[1:00:26]** DSX but our layout. DSX is a server  
**[1:00:30]** component meaning that I cannot just add  
**[1:00:33]** a client component to it I have to uh  
**[1:00:37]** ensure that there will not be any  
**[1:00:39]** hydration errors especially with models  
**[1:00:42]** because there are a lot of ways you can  
**[1:00:44]** trigger a model and that can cause the  
**[1:00:47]** synchronization between the server side  
**[1:00:49]** rendering and the client side rendering  
**[1:00:51]** for example the server will not have any  
**[1:00:53]** model open but the client will  
**[1:00:56]** and that is going to throw a hydration  
**[1:00:58]** error so this way I ensure that until  
**[1:01:03]** this life cycle has run which is only  
**[1:01:06]** something that can happen in the client  
**[1:01:08]** component I return null so if it has not  
**[1:01:12]** mounted if I am in server side rendering  
**[1:01:15]** in that case I will return null so that  
**[1:01:18]** there is no hydration error possible of  
**[1:01:21]** happening so this is a small trick that  
**[1:01:23]** you can do whenever you have that  
**[1:01:24]** hydration error you will see me do this  
**[1:01:27]** a couple of times in the project I will  
**[1:01:29]** try to do my best to demonstrate this is  
**[1:01:31]** more of a precaution to avoid it so I  
**[1:01:34]** can't exactly demonstrate it right now  
**[1:01:36]** but there will be one case when we build  
**[1:01:39]** the store part where you will actively  
**[1:01:41]** see that hydration error being thrown  
**[1:01:43]** and this is exactly how we are going to  
**[1:01:45]** fix it great so this is what happens if  
**[1:01:49]** our app is not mounted meaning that we  
**[1:01:51]** are in server side we are not going to  
**[1:01:53]** render any models in server side but if  
**[1:01:56]** we are on the client go ahead and open  
**[1:01:59]** uh a fragment and render the store model  
**[1:02:02]** which you can import from add/  
**[1:02:05]** components models store model one more  
**[1:02:07]** practice I do in my code is I separate  
**[1:02:10]** Global Imports like this from my local  
**[1:02:13]** Imports like that so I separate that  
**[1:02:15]** with a space you can follow that  
**[1:02:17]** convention or you don't have to but I  
**[1:02:19]** like to be consistent with my code great  
**[1:02:21]** and now that I have this model provider  
**[1:02:24]** as I said we're going to go ahead and go  
**[1:02:26]** into app folder layout. DSX and just  
**[1:02:30]** inside uh this body right here so I'm  
**[1:02:33]** going to collapse this entire  
**[1:02:36]** thing and I'm going to add uh the model  
**[1:02:40]** provider like this and you can import  
**[1:02:42]** the model Provider from at/ providers  
**[1:02:44]** model provider and I'm going to do the  
**[1:02:46]** same organization here like this I think  
**[1:02:49]** this looks much better and it's logical  
**[1:02:52]** so we know okay these are the Global  
**[1:02:54]** Imports this is my personal and this is  
**[1:02:57]** uh a relative import from do/ globals  
**[1:03:00]** great so now that we have that what I  
**[1:03:02]** want to do is I want to attempt and  
**[1:03:04]** Trigger it instead of this test model  
**[1:03:07]** right here which is in our root page  
**[1:03:10]** right here so we're going to delete this  
**[1:03:12]** model right here and let's go back and  
**[1:03:14]** write root page like this and we're  
**[1:03:17]** going to write some use state to trigger  
**[1:03:20]** it uh and open so let's go ahead and  
**[1:03:24]** let's extract the on open function from  
**[1:03:26]** twoand and is open state from twoand so  
**[1:03:30]** you already saw that we can do that  
**[1:03:31]** using cons store model is equal use  
**[1:03:34]** store model like this and you can import  
**[1:03:36]** use store model from at/ hooks uh use  
**[1:03:39]** store model like that but there is also  
**[1:03:41]** another way you can do that so this  
**[1:03:43]** store model works fine but it doesn't  
**[1:03:46]** work fine when you need to use it inside  
**[1:03:48]** uh us effect so what you can do is you  
**[1:03:51]** can write on open like this and then use  
**[1:03:54]** the state and directly import state DOT  
**[1:03:58]** on open like this and you can do the  
**[1:04:01]** same thing for our status is open like  
**[1:04:05]** this perfect and now that we have that  
**[1:04:08]** let's add the use effect here you can  
**[1:04:10]** import the use effect from react again  
**[1:04:13]** I'm going to separate my  
**[1:04:14]** inputs let's go ahead don't forget to  
**[1:04:17]** add a dependency array and just put the  
**[1:04:20]** semic colum in the right place and first  
**[1:04:22]** I'm going to check if it's not open so  
**[1:04:24]** if the model is not open  
**[1:04:26]** in that case I'm going to open it like  
**[1:04:29]** that and all I have to add in my  
**[1:04:31]** dependency array is is open and onop  
**[1:04:34]** like this great and you can see that  
**[1:04:37]** that triggered our create store model  
**[1:04:39]** and if I try to close it you can see  
**[1:04:42]** that I can't that's exact Behavior I  
**[1:04:44]** want from this model because this model  
**[1:04:47]** is going to hold the form and this form  
**[1:04:50]** is going to redirect once we create um  
**[1:04:54]** the our first store and from the  
**[1:04:58]** navigation bar we are not going to have  
**[1:05:00]** this exact feature so obviously when I  
**[1:05:02]** open it in my navigation bar I will be  
**[1:05:04]** able to close it but if I'm viewing it  
**[1:05:06]** from this root uh organization file that  
**[1:05:10]** is going to mean that I don't have any  
**[1:05:12]** store created yet so I don't want to  
**[1:05:15]** allow the user to go anywhere else  
**[1:05:17]** besides this model right here perfect so  
**[1:05:21]** you successfully added your first  
**[1:05:23]** reusable model and it uses Global store  
**[1:05:26]** to be triggered so in my opinion this is  
**[1:05:29]** a much better way of triggering our  
**[1:05:30]** models than having to write store model  
**[1:05:34]** uh every single time and then having to  
**[1:05:37]** add the is open and blah blah blah so I  
**[1:05:40]** think this is a much better way because  
**[1:05:42]** our model Now lies inside the app layout  
**[1:05:46]** inside the model provider so all of the  
**[1:05:48]** models we want globally accessible can  
**[1:05:50]** be here and then we can easily trigger  
**[1:05:53]** them however we want inside the root  
**[1:05:55]** page inside the out routs whatever you  
**[1:05:58]** want to do and you don't have to render  
**[1:06:00]** them there I think this is a much better  
**[1:06:02]** way of doing things great so I'm going  
**[1:06:04]** to collapse everything and close  
**[1:06:06]** everything and what we are going to do  
**[1:06:07]** next is we're going to add some shed  
**[1:06:09]** cnii components to create a form and  
**[1:06:13]** you're also going to learn how to  
**[1:06:15]** validate your forms using Zod and react  
**[1:06:18]** hook  
**[1:06:20]** form now let's go ahead and let's add  
**[1:06:24]** the actual form for our create store  
**[1:06:27]** model in order to do that I want you to  
**[1:06:30]** go back in shaten UI and I want you to  
**[1:06:33]** find the form component right here in  
**[1:06:36]** the sidebar as you can see you can read  
**[1:06:39]** some description about this form and you  
**[1:06:41]** can see uh what underlying packages it  
**[1:06:44]** uses in this case it's going to be react  
**[1:06:46]** hook form and Zod perfect so in order to  
**[1:06:50]** do that what we have to do is we have to  
**[1:06:52]** run the command npx shed CN UI at latest  
**[1:06:57]** at form so copy this under npm like this  
**[1:07:01]** I'm going to go open my terminal right  
**[1:07:03]** here I will shut down the application  
**[1:07:05]** and I'm going to run this command so npx  
**[1:07:07]** shat cn- UI at latest add form and I'm  
**[1:07:11]** going to press Y and there we go now  
**[1:07:14]** it's installing my form and installing a  
**[1:07:18]** label and while we are here I also want  
**[1:07:20]** to add another component called input so  
**[1:07:23]** it's right here below form so we have  
**[1:07:25]** form hover card and input right here  
**[1:07:28]** because of course we're going to need  
**[1:07:29]** inputs in our form so again npx shed cn-  
**[1:07:33]** UI at latest add input so go ahead and  
**[1:07:37]** copy that npm as  
**[1:07:39]** well and press enter in your terminal  
**[1:07:42]** and Y again and there we go it added it  
**[1:07:46]** perfect now you can go ahead and npm run  
**[1:07:48]** Dev your project again and just remember  
**[1:07:51]** to refresh perfect let's see what has  
**[1:07:55]** been added to our project so inside of  
**[1:07:57]** my UI I now have the form component I  
**[1:08:01]** have the input component and the label  
**[1:08:03]** component perfect you can see this form  
**[1:08:06]** has a lot of components and it uses  
**[1:08:10]** react hook form in the underlying hooks  
**[1:08:14]** which is perfect because we are already  
**[1:08:15]** familiar with react hook form we used it  
**[1:08:18]** in some of my previous tutorials you can  
**[1:08:19]** see there's a lot of stuff going on here  
**[1:08:22]** and this is very good code which is  
**[1:08:24]** going to enable to write very good forms  
**[1:08:28]** perfect now let's go ahead and let's go  
**[1:08:32]** into our components models stor model.  
**[1:08:35]** DSX first thing I want to do is I want  
**[1:08:38]** to define a schema for my form so I'm  
**[1:08:41]** going to do that outside of the store  
**[1:08:42]** model I'm going to write const form  
**[1:08:46]** schema is equal to Z now we have to  
**[1:08:50]** import Zod in a specific way so import  
**[1:08:54]** asteris s z from Zod like that perfect  
**[1:09:00]** and now we can go ahead and write z  
**[1:09:03]** doob and inside write name Z do  
**[1:09:07]** string Min one like this so at least one  
**[1:09:11]** character is required to properly name  
**[1:09:14]** our store perfect and now that we have  
**[1:09:17]** that let's define the hook for our form  
**[1:09:21]** so inside of store model this time go  
**[1:09:23]** ahead and write const form is equal use  
**[1:09:27]** form which you can import fromt do/ UI  
**[1:09:32]** form oh my  
**[1:09:34]** apologies use form from react hook form  
**[1:09:38]** my apologies I thought that it was an  
**[1:09:40]** export from uh from this new component  
**[1:09:44]** that we have form right here but let's  
**[1:09:46]** check use form is not inside okay great  
**[1:09:50]** now that we have that go ahead uh just  
**[1:09:53]** confirm you imported use form from react  
**[1:09:55]** hook form and move it to the top  
**[1:09:57]** alongside zot open pointy brackets right  
**[1:10:00]** here and write z do infer like this open  
**[1:10:04]** pointed brackets again and write type of  
**[1:10:07]** form schema like this great open  
**[1:10:10]** parenthesis and open an object inside  
**[1:10:13]** now let's add our resolver so that our  
**[1:10:16]** form can actually be validated using Zod  
**[1:10:19]** so resolver like this is going to be Zod  
**[1:10:22]** resolver like that so I think we're  
**[1:10:25]** going to have to add a package for this  
**[1:10:27]** form schema like this so it cannot find  
**[1:10:30]** Zod resolver which is imported from Hook  
**[1:10:33]** form resolvers Zod so let me just  
**[1:10:35]** quickly check if maybe Shad CN has added  
**[1:10:38]** this or not so let's see Zod resolver  
**[1:10:42]** from at hook form SL resolvers SL Zod I  
**[1:10:48]** do have it in my project so obviously  
**[1:10:51]** let me just check my uh changes so in  
**[1:10:55]** package Json after I ran uh the add form  
**[1:10:59]** yes hook form resolvers has been added  
**[1:11:02]** to my project so you can check if you  
**[1:11:04]** have inside of your package.json go  
**[1:11:07]** ahead and find hook for/ resolvers if  
**[1:11:10]** it's here that is completely fine you  
**[1:11:12]** can continue watching the tutorial and  
**[1:11:15]** just add this import Zod resolver from  
**[1:11:17]** hook for/ resolvers it looks like the  
**[1:11:19]** intellisense for the import did not work  
**[1:11:22]** and that's why I assumed that maybe we  
**[1:11:24]** did not have the package installed but  
**[1:11:26]** looks like the shat ceni uh command  
**[1:11:29]** lined uh uh interface added it for us in  
**[1:11:33]** case you're having problems for any  
**[1:11:34]** reason you don't have this hook form or  
**[1:11:36]** you don't have react hook form you can  
**[1:11:39]** install those packages so make sure you  
**[1:11:41]** have hook form resolvers and make sure  
**[1:11:44]** you have uh where is it  
**[1:11:47]** react hook form right here perfect and  
**[1:11:52]** now we can continue so inside of our  
**[1:11:54]** form hook right here here let's add  
**[1:11:56]** default values like this and I'm going  
**[1:11:59]** to give it a name of an empty string  
**[1:12:03]** like this great so now I have a form and  
**[1:12:07]** now I'm going to write an onsubmit  
**[1:12:09]** function for which is going to be  
**[1:12:11]** triggered uh in our uh form right here  
**[1:12:16]** so it's going to be an empty function  
**[1:12:17]** for now so const on submit it's going to  
**[1:12:20]** be a synchronous so we're going to  
**[1:12:21]** prepare that because we are going to  
**[1:12:22]** make some calls it's going to accept  
**[1:12:25]** values which are type of z.  
**[1:12:28]** infer open pointy brackets type of form  
**[1:12:32]** schema like this go ahead and open an  
**[1:12:35]** arrow function and for now I'm just  
**[1:12:38]** going to write a commment to do create  
**[1:12:42]** store like this but if you want to what  
**[1:12:45]** you can do is console log values like  
**[1:12:49]** this so you can see what you're working  
**[1:12:52]** with perfect and now that we have that  
**[1:12:54]** let's go ahead and let's actually create  
**[1:12:57]** our form so I'm going to remove this  
**[1:12:59]** text right here and I'm going to create  
**[1:13:00]** a div and this div is going to have a  
**[1:13:03]** class name of space-  
**[1:13:05]** y-4 p y-2 and pb-4 so we are giving it  
**[1:13:10]** some spacing for all of the fields which  
**[1:13:12]** are going to be inside and before we  
**[1:13:14]** continue wrap this entire thing inside  
**[1:13:16]** of a div because our button is not going  
**[1:13:19]** to be needing this spacing right here  
**[1:13:22]** and so we're obviously going to add a  
**[1:13:23]** button somewhere here we'll see at least  
**[1:13:26]** that's what I'm planning now great and  
**[1:13:29]** now let's actually add our form so form  
**[1:13:33]** which you can import from  
**[1:13:35]** DOI form so let's see how that was  
**[1:13:38]** imported right here do/ UI form and  
**[1:13:40]** change this to slash components UI form  
**[1:13:44]** like this I clicked save and I didn't  
**[1:13:47]** close the tag so obviously I have this  
**[1:13:48]** error right  
**[1:13:50]** here okay and now let's go ahead and  
**[1:13:53]** spread the entire  
**[1:13:55]** uh  
**[1:13:57]** form like this and we have this form  
**[1:14:01]** from this hook right here perfect so now  
**[1:14:04]** inside what you can do is open the  
**[1:14:07]** actual HTML element for the form like  
**[1:14:10]** this and give it an onsubmit of form.  
**[1:14:15]** handle submit onsubmit like this so now  
**[1:14:19]** this handle submit is going to use our  
**[1:14:21]** own submit function and provide the  
**[1:14:24]** values which are going to be defined  
**[1:14:26]** inside with our inputs  
**[1:14:29]** great now let's go ahead and let's add  
**[1:14:32]** the form field so form field is going to  
**[1:14:35]** be imported again from at/ components  
**[1:14:38]** slui SL form like this  
**[1:14:43]** great and now this form field is going  
**[1:14:46]** to have a couple of props it's going to  
**[1:14:48]** have a control of form.  
**[1:14:51]** control it's going to have a name of  
**[1:14:53]** name  
**[1:14:55]** is going to have a  
**[1:14:58]** render which is going to take this Arrow  
**[1:15:01]** function and immediately let's extract  
**[1:15:04]** field inside and then go ahead and just  
**[1:15:08]** return uh something inside like this and  
**[1:15:12]** it's going to be a self-closing tag so  
**[1:15:14]** this is I'm getting an error that the  
**[1:15:15]** children is not the type of this that is  
**[1:15:18]** because you can see that I open the form  
**[1:15:19]** field here and I close it here but it's  
**[1:15:21]** a self-closing tag without children so I  
**[1:15:24]** actually have to remove this closing tag  
**[1:15:26]** and add a self closing tag to it and now  
**[1:15:29]** the error has gone away now let's  
**[1:15:31]** actually render something inside so I'm  
**[1:15:33]** going to render form item again from at/  
**[1:15:36]** components ui/ form like this so let's  
**[1:15:40]** see form item form field and form so far  
**[1:15:43]** imported from s/ components UI form make  
**[1:15:45]** sure you don't accidentally import it  
**[1:15:47]** from react hook form so from react form  
**[1:15:50]** we only imported use form and make sure  
**[1:15:53]** you don't accidentally import something  
**[1:15:55]** from radic great now that we have this  
**[1:15:58]** form item let's add the form label again  
**[1:16:01]** you can import it from the same  
**[1:16:03]** place and inside I'm going to write name  
**[1:16:07]** like this and there we go you can see  
**[1:16:09]** how our little name has appeared right  
**[1:16:11]** here perfect and now let's add form  
**[1:16:13]** control again you can import that from  
**[1:16:16]** UI components form and let's add the  
**[1:16:19]** input component now make sure you import  
**[1:16:22]** input from do/ uiinput  
**[1:16:25]** and I'm going to immediately change this  
**[1:16:26]** to slash components like this perfect  
**[1:16:31]** now let's go ahead here so input is a  
**[1:16:33]** self- closing tag uh and I want to give  
**[1:16:36]** it a couple of properties so placeholder  
**[1:16:39]** is going to be e Commerce for  
**[1:16:44]** example and I'm going to pass  
**[1:16:46]** in the entire field so what does this  
**[1:16:50]** mean exactly well if you ever worked  
**[1:16:53]** with inputs you know that they take on  
**[1:16:55]** change they take value prop on blur and  
**[1:16:58]** on Focus usually we have to write those  
**[1:17:01]** ourselves but this way we are spreading  
**[1:17:04]** the field prop and if you hover and if  
**[1:17:07]** you explore a little bit you can see  
**[1:17:10]** what the field prop has it has on change  
**[1:17:12]** on blur value name and ref so this way I  
**[1:17:16]** just spread the field prop inside this  
**[1:17:19]** input and that way I'm now handling on  
**[1:17:22]** change value on blur ref and name props  
**[1:17:26]** from it perfect that is exactly what I  
**[1:17:30]** wanted and now what I want to do is  
**[1:17:33]** inside of this form but outside of this  
**[1:17:37]** form field I'm going to create a div and  
**[1:17:39]** I'm going to give this a class name of  
**[1:17:42]** padding top six to separate it a little  
**[1:17:44]** bit I'm going to give it a space- X-2  
**[1:17:47]** because I'm going to have two elements  
**[1:17:49]** inside of this div so I'm going to need  
**[1:17:51]** to separate them a little bit it's going  
**[1:17:53]** to have Flex I items Das Center so  
**[1:17:56]** they're equally aligned justify end  
**[1:17:59]** because I want to have them in the right  
**[1:18:01]** corner of my model right here and  
**[1:18:04]** alongside justify end it's also going to  
**[1:18:06]** have w- full so it takes the whole space  
**[1:18:09]** and what I'm going to add here is a  
**[1:18:11]** button from dot do slui button like this  
**[1:18:15]** and of course I'm going to change that  
**[1:18:17]** to slash components like this perfect  
**[1:18:20]** and now I have a button here and this  
**[1:18:22]** one is going to say cancel like this and  
**[1:18:25]** then I'm going to duplicate  
**[1:18:27]** it like that and this one is going to  
**[1:18:30]** say continue like that now let's go  
**[1:18:33]** ahead and play with variance a little  
**[1:18:35]** bit so this is a cancel button and I  
**[1:18:37]** want it I want to differentiate it from  
**[1:18:39]** the continue button so I'm going to  
**[1:18:41]** write the  
**[1:18:42]** variant outline like this perfect and on  
**[1:18:47]** click for the cancel button I'm going to  
**[1:18:50]** run an arrow function my apologies I'm  
**[1:18:52]** not going to write an arrow function  
**[1:18:54]** instead I'm going to use this store  
**[1:18:56]** model hook right here and I'm just going  
**[1:18:58]** to write store model do on close like  
**[1:19:01]** this so I'm just going to collapse this  
**[1:19:02]** for you so you can nicely  
**[1:19:05]** see everything it has perfect and for  
**[1:19:09]** this one all I'm going to do is I'm  
**[1:19:11]** going to put  
**[1:19:12]** type submit so I don't need an explicit  
**[1:19:16]** onclick on this button because this  
**[1:19:19]** button is inside of the form element  
**[1:19:22]** meaning that once I click on this button  
**[1:19:25]** it's going to trigger the onsubmit prop  
**[1:19:28]** passed to this form right here so let's  
**[1:19:31]** go ahead and try and click here you can  
**[1:19:34]** see that I have a name right here  
**[1:19:36]** written in red that is because we have  
**[1:19:38]** an error but we are missing an error  
**[1:19:40]** message that's because I forgot to add  
**[1:19:43]** it so let's go ahead let's go back into  
**[1:19:45]** our form field right here inside this  
**[1:19:47]** render prop and just below form control  
**[1:19:50]** go ahead and add form message which is  
**[1:19:53]** another component you can import from  
**[1:19:55]** at/ components UI form so let's just see  
**[1:19:59]** where I added it it's right here form  
**[1:20:01]** message so you can see we have a lot of  
**[1:20:03]** components I'm just going to collapse  
**[1:20:05]** all of that for you so you don't have to  
**[1:20:07]** strain your eyes or pause the video for  
**[1:20:10]** the perfect scroll position there we go  
**[1:20:13]** so we have form form control form field  
**[1:20:15]** form item form label form message from  
**[1:20:18]** at/ components UI form we have input  
**[1:20:22]** from UI input button from UI button  
**[1:20:24]** model from UI model and use store model  
**[1:20:27]** from hooks use store model and these are  
**[1:20:29]** the Global Imports perfect and now we  
**[1:20:32]** have the message as well and now let's  
**[1:20:35]** go ahead and let's check our console log  
**[1:20:37]** which we've written right here in the  
**[1:20:39]** onsubmit I added a cons log of the  
**[1:20:41]** values so I'm going to open uh my tab  
**[1:20:44]** right here I open the inspect element  
**[1:20:46]** but it's uh it it's not on my side there  
**[1:20:49]** we go okay so it's right here let's go  
**[1:20:52]** ahead and write test I'm just going  
**[1:20:54]** going to close this and click continue  
**[1:20:56]** and there we go you can see that it has  
**[1:20:58]** successfully been passed to this  
**[1:21:00]** onsubmit function right here which means  
**[1:21:03]** that these values are ready to be sent  
**[1:21:05]** to the server where we can add them to  
**[1:21:08]** the database great great job you added  
**[1:21:12]** some very important components which  
**[1:21:14]** we're going to reuse throughout the  
**[1:21:15]** entire project we're going to have a lot  
**[1:21:17]** of forms in this project and you have a  
**[1:21:20]** fully working uh fully working Zod  
**[1:21:23]** validation of your form perfect great  
**[1:21:27]** great  
**[1:21:28]** job now let's continue and let's add our  
**[1:21:32]** Prisma packages so we can safely connect  
**[1:21:34]** that to Planet scale so first things  
**[1:21:37]** first let's go into our terminal the  
**[1:21:40]** first package we're going to have to  
**[1:21:41]** install so I've shut down my application  
**[1:21:43]** now and the first package I'm going to  
**[1:21:45]** install is mpm install Das capital D  
**[1:21:49]** Prisma this means that it's going to be  
**[1:21:50]** saved in Dev dependencies so run this  
**[1:21:54]** and wait a couple of seconds and make  
**[1:21:56]** sure it is  
**[1:21:57]** installed after this is done go ahead  
**[1:22:00]** and run another command mpm install add  
**[1:22:04]** Prisma SL client like this and again  
**[1:22:08]** just wait a couple of seconds and make  
**[1:22:10]** sure it is  
**[1:22:13]** installed and now you can go ahead and  
**[1:22:16]** run npx  
**[1:22:18]** Prisma in it like this and just press  
**[1:22:21]** enter and there you go let's take a look  
**[1:22:24]** look at what has been added to our  
**[1:22:26]** project you can see that it says that  
**[1:22:28]** the schema was created at prisas schema.  
**[1:22:32]** Prisma great let's go ahead and let's  
**[1:22:35]** take a look at our project now so you  
**[1:22:37]** can see that I have a new Prisma folder  
**[1:22:39]** inside I have a schema. Prisma right now  
**[1:22:42]** it's set to postra SQL we're going to  
**[1:22:45]** modify that to use MySQL because that's  
**[1:22:47]** what we're going to work with we have  
**[1:22:49]** the environment variable uh sorry we  
**[1:22:51]** have we are loading the URL of our  
**[1:22:53]** database using the environment iable  
**[1:22:54]** called database URL so let's take a look  
**[1:22:57]** at our environment file and see if  
**[1:22:59]** anything has been added and you can see  
**[1:23:01]** how it preserved our existing  
**[1:23:02]** environment variables and it added this  
**[1:23:05]** big comment that this was inserted by  
**[1:23:07]** Prisma in it and this way we have this  
**[1:23:10]** dummy database URL postra SQL link right  
**[1:23:15]** here of course we're going to change  
**[1:23:16]** that to our planet scale URL later what  
**[1:23:20]** I want to do now before we move on to  
**[1:23:22]** Planet scale is just create a lib for  
**[1:23:25]** our Prisma database so close everything  
**[1:23:28]** and go into lib folder you already have  
**[1:23:30]** it and it was added by shet CN UI you  
**[1:23:33]** can see right here in utils you have the  
**[1:23:36]** CN function which is used to merge our  
**[1:23:39]** class names in Tailwind so inside this  
**[1:23:41]** lib folder go ahead and create a new  
**[1:23:43]** file prismad db. TS like that go ahead  
**[1:23:48]** and import Prisma client from at SL  
**[1:23:53]** Prisma SL client like this now let's go  
**[1:23:55]** ahead and write declare Global bar  
**[1:24:00]** Prisma which is a type of Prisma client  
**[1:24:03]** or undefined like this and now let's  
**[1:24:07]** write const Prisma DB is equal to Global  
**[1:24:11]** this. Prisma pipe pipe new Prisma client  
**[1:24:17]** like this and now let's write a simple  
**[1:24:19]** if clause which is going to decide  
**[1:24:20]** whether to use Global this or is it safe  
**[1:24:23]** to add uh to initiate a new Prisma  
**[1:24:26]** client so if process. environment. node  
**[1:24:30]** environment is not identical to  
**[1:24:33]** production so if we are in development  
**[1:24:36]** in that case go ahead and write Global  
**[1:24:38]** this. Prisma is equal to Prisma DB like  
**[1:24:42]** that so this is going to save us uh  
**[1:24:46]** because if we initialize new Prisma  
**[1:24:48]** client every single time so if you just  
**[1:24:50]** did this and exported this what would  
**[1:24:53]** happen is that next 13 uh with its hot  
**[1:24:57]** reloading would initiate a bunch of  
**[1:24:59]** these Prisma instances causing a warning  
**[1:25:02]** and degration of performance in your  
**[1:25:04]** development so now what you have to do  
**[1:25:07]** is export default Prisma BB like that  
**[1:25:12]** perfect and now you have the Ule and if  
**[1:25:15]** you're wondering why we added this well  
**[1:25:17]** try and remove it and you will see that  
**[1:25:18]** Global disc has an error because it  
**[1:25:20]** doesn't have Prisma so we added the  
**[1:25:23]** Prisma to Global disc this that's why we  
**[1:25:25]** added this great now let's go ahead and  
**[1:25:27]** set up our planet  
**[1:25:29]** scale so right here I have the planet  
**[1:25:33]** scale uh website you can either use the  
**[1:25:35]** link in my description or you can Google  
**[1:25:37]** Planet scale and press on the first link  
**[1:25:40]** go ahead and find the sign in button and  
**[1:25:43]** I'm going to use uh one of this to yeah  
**[1:25:46]** if you if you don't have an account just  
**[1:25:47]** click sign up for an account right here  
**[1:25:49]** you can continue with GitHub or you can  
**[1:25:51]** create a new account so I'm just going  
**[1:25:53]** to do that very quickly  
**[1:25:55]** great and you should see a landing  
**[1:25:56]** screen similar to this one so if you  
**[1:25:59]** want to you can click see how Planet  
**[1:26:01]** scale works so that's going to give you  
**[1:26:03]** an idea of what you're going to build  
**[1:26:05]** but instead I'm going to click on this  
**[1:26:06]** little button right here which says  
**[1:26:08]** ready to create so I'm just going to  
**[1:26:10]** zoom in a little bit so this button  
**[1:26:12]** right here I'm going to create my  
**[1:26:14]** database so this one is going to be  
**[1:26:16]** called e-commerce dadmin and I'm just  
**[1:26:19]** going to click create database I'm going  
**[1:26:21]** to leave the region as it is and now you  
**[1:26:23]** can see right here that my database has  
**[1:26:26]** been successfully created I'm going to  
**[1:26:28]** zoom out a little bit and we have to  
**[1:26:31]** wait until it has been initialized after  
**[1:26:34]** the database has been initialized we're  
**[1:26:36]** going to get a prompt here to connect so  
**[1:26:39]** for now just be patient and wait until  
**[1:26:42]** this is initialized I'm going to pause  
**[1:26:44]** my screen and I'm going to show you how  
**[1:26:45]** it looks once it's  
**[1:26:47]** done great as you can see it's still  
**[1:26:50]** initializing something here but there we  
**[1:26:53]** go now it's done and now I have this  
**[1:26:55]** button get connection strings and I also  
**[1:26:58]** have this prompt ready to connect to  
**[1:27:00]** your database so I'm going to click this  
**[1:27:02]** right here and it prompts us to create a  
**[1:27:05]** new password so you can leave this  
**[1:27:07]** exactly as it is and click create  
**[1:27:10]** password and there we go now what's cool  
**[1:27:13]** about uh Planet scale is that you can  
**[1:27:15]** choose connect with and select Prisma  
**[1:27:19]** right here and there we go now you can  
**[1:27:21]** see it gave you the a do environment  
**[1:27:23]** file and the things you need to modify  
**[1:27:26]** in your schema. Prisma so first I'm  
**[1:27:28]** going to go ahead and grab this  
**[1:27:30]** environment file I'm going to keep copy  
**[1:27:33]** right here I'm going to expand my code  
**[1:27:35]** screen and I'm going to go inside my DOT  
**[1:27:38]** environment right here and I'm going to  
**[1:27:40]** replace this entire database URL string  
**[1:27:43]** with this new database URL uh holding  
**[1:27:46]** the MySQL my password and everything  
**[1:27:50]** inside perfect and now what I have to do  
**[1:27:53]** is I have to go into my schema. Prisma  
**[1:27:57]** right here so go into Prisma folder  
**[1:27:59]** schema. Prisma and let's go ahead and  
**[1:28:02]** let's modify the provider according to  
**[1:28:04]** this right here so the provider instead  
**[1:28:07]** of postra SQL is going to be MySQL like  
**[1:28:11]** this and let's go ahead and add relation  
**[1:28:14]** mode as well which is going to be Prisma  
**[1:28:17]** like this perfect and the rest can stay  
**[1:28:19]** the same if you want you can copy this  
**[1:28:21]** and then paste it here but it was very  
**[1:28:23]** simple to modify great you've  
**[1:28:26]** successfully connected um you've  
**[1:28:28]** successfully connected to Planet scale  
**[1:28:30]** so what I'm going to do now is I'm going  
**[1:28:31]** to add a simplified model of our store  
**[1:28:36]** and then we're going to attempt to push  
**[1:28:38]** that to the database to see if we are  
**[1:28:41]** successfully connected or not so let's  
**[1:28:43]** go ahead and let's write model store  
**[1:28:46]** like this let's give it an ID which is  
**[1:28:49]** going to be a type of a string it's  
**[1:28:51]** going to be an ID and it's going to be  
**[1:28:55]** uh default to uyu ID like this great  
**[1:28:59]** let's give it a name which is also a  
**[1:29:01]** type of string let's give it a user ID  
**[1:29:04]** which is also a type of string if you  
**[1:29:06]** want that there is a certain practice  
**[1:29:08]** here that you align everything in one  
**[1:29:10]** line I think it looks nice on eyes but  
**[1:29:13]** of course you don't have to spend time  
**[1:29:14]** doing this great and now that it has  
**[1:29:17]** this let's also give it a created at  
**[1:29:19]** which is going to be a date time and  
**[1:29:21]** it's going to have a default operation  
**[1:29:25]** uh of now like that and updated that is  
**[1:29:29]** also going to be a date time and it's  
**[1:29:31]** going to have uh at updated at uh type  
**[1:29:36]** right here great so now we have this now  
**[1:29:39]** let's go ahead in our  
**[1:29:42]** terminal and let's just try and run uh  
**[1:29:46]** npx Prisma  
**[1:29:49]** generate and there we go so what happens  
**[1:29:52]** now well nothing nothing has been sent  
**[1:29:54]** to the database yet but you can see that  
**[1:29:57]** our nod modules Prisma client has been  
**[1:30:00]** updated that means that now in the code  
**[1:30:03]** I'm just going to attempt something so  
**[1:30:05]** go into app folder go into layout. DSX  
**[1:30:09]** right here go ahead and write con store  
**[1:30:13]** is equal to Prisma DB and import Prisma  
**[1:30:17]** DB from at/ li/ Prisma DB and let's see  
**[1:30:21]** if it's going to autocomplete store so  
**[1:30:24]** dot store there we go and now I can use  
**[1:30:28]** find I can use delete I can use update  
**[1:30:32]** great so that's what npx Prisma generate  
**[1:30:35]** did it added Store to our uh node module  
**[1:30:40]** of Prisma so we can safely use it in our  
**[1:30:42]** code with intellisense so I just removed  
**[1:30:45]** that from the layout that was just to  
**[1:30:47]** test you don't have to add anything from  
**[1:30:48]** the layout I just wanted to demonstrate  
**[1:30:50]** you what npx Prisma generate did great  
**[1:30:54]** and now let's check if we successfully  
**[1:30:56]** set up our database string so for that  
**[1:30:59]** after you've run npx Prisma generate go  
**[1:31:01]** ahead and run npx Prisma DB push like  
**[1:31:05]** this and let's see if that is going to  
**[1:31:07]** work so I'm just going to wait a couple  
**[1:31:09]** of seconds and there we go your database  
**[1:31:12]** is now in sync with your Prisma schema  
**[1:31:15]** perfect so we can actually go ahead and  
**[1:31:18]** refresh this and you can see I have one  
**[1:31:21]** table right here and it's a store table  
**[1:31:24]** perfect that is exactly what I wanted so  
**[1:31:27]** we have the ID the name user ID created  
**[1:31:30]** at and updated that perfect if you had  
**[1:31:33]** any trouble running this go ahead and  
**[1:31:36]** check the following check that your  
**[1:31:38]** environment variable is correct make  
**[1:31:41]** sure you didn't accidentally put a space  
**[1:31:43]** before this make sure you don't have  
**[1:31:46]** space at the end basically make sure  
**[1:31:48]** that you copied it exactly from the  
**[1:31:50]** connection strings that was provided to  
**[1:31:52]** you in Planet scale  
**[1:31:54]** uh other than that you can also check  
**[1:31:57]** that you don't accidentally use  
**[1:31:59]** environment. local because for me that  
**[1:32:02]** happened during development I had a  
**[1:32:04]** environment. looc file and unfortunately  
**[1:32:08]** schema could not read from it so when I  
**[1:32:10]** ran the command npx Prisma push I got an  
**[1:32:14]** error so make sure you have that set up  
**[1:32:17]** if everything is working great job you  
**[1:32:20]** can now uh go ahead and we we're  
**[1:32:22]** actually going to go attempt to create  
**[1:32:24]** the store model and push it in our  
**[1:32:27]** database now so in order to do that we  
**[1:32:30]** have to create an API route so feel free  
**[1:32:33]** to start your project with mpm run Dev  
**[1:32:36]** if you want you can keep Planet scale  
**[1:32:38]** open if you want to play around with it  
**[1:32:40]** or you can close it whatever you want so  
**[1:32:42]** I'm going to refresh my Local Host right  
**[1:32:44]** here and before I continue back into  
**[1:32:48]** this form and actually fill the onsubmit  
**[1:32:50]** with something I'm going to create the  
**[1:32:52]** API route that we we are going to call  
**[1:32:55]** so inside the app folder go ahead and  
**[1:32:57]** create a new folder called API this is a  
**[1:33:00]** reserved folder for well you guessed it  
**[1:33:03]** API routes and we're going to use  
**[1:33:05]** something called route handlers so  
**[1:33:08]** inside of this folder go ahead and  
**[1:33:10]** create a new folder called stores like  
**[1:33:13]** this and inside create a new file called  
**[1:33:16]** route. DS like that and we are going to  
**[1:33:20]** go ahead and write export asynchronous  
**[1:33:22]** function post  
**[1:33:24]** like this and it is going to accept a  
**[1:33:27]** request which is a type of request like  
**[1:33:29]** this and we're going to open a function  
**[1:33:32]** like that let's open a try and catch  
**[1:33:35]** function here so I'm going to write  
**[1:33:36]** catch and inside of here let's catch  
**[1:33:39]** that error let's resolve that first so a  
**[1:33:42]** big uh tip that I want to give you here  
**[1:33:45]** is to conso log your errors especially  
**[1:33:48]** during development in production you can  
**[1:33:49]** think of any other logger you want to  
**[1:33:51]** use you've heard of that's completely  
**[1:33:52]** fine but in vment this is going to help  
**[1:33:55]** you a lot so this is a store API route  
**[1:33:59]** so go ahead and write  
**[1:34:02]** console.log and you can use kind of  
**[1:34:04]** square brackets like this stores unor  
**[1:34:08]** poost so you know that this is in the  
**[1:34:10]** stores folder like here in the post  
**[1:34:13]** method and just tag that error right  
**[1:34:16]** here so if anything goes wrong you can  
**[1:34:19]** always look at your terminal and you're  
**[1:34:21]** going to see this and then you know okay  
**[1:34:23]** okay whatever went wrong whatever is the  
**[1:34:26]** reason I got an error in my form for  
**[1:34:28]** example I know this is where I have to  
**[1:34:30]** look perfect and let's actually return  
**[1:34:33]** what we have to so return new next  
**[1:34:36]** response which you can import from next  
**[1:34:38]** SLS server right here at the top go  
**[1:34:41]** ahead and write internal error like this  
**[1:34:45]** comma open an object and give it a  
**[1:34:47]** status of 500 like this perfect now  
**[1:34:52]** let's go and let's try and create the  
**[1:34:54]** store uh using uh the information we  
**[1:34:58]** have so first things first I want to use  
**[1:35:01]** clerk to authenticate this post route so  
**[1:35:04]** I'm going to write const user ID is  
**[1:35:07]** equal to Al like this and we can import  
**[1:35:11]** out from clerk so let's go ahead and  
**[1:35:14]** write  
**[1:35:16]** import out from at clerk  
**[1:35:21]** sljs great so now we have access to the  
**[1:35:25]** currently logged in user ID who is  
**[1:35:27]** trying to create a new store using our  
**[1:35:31]** API so let's check if we don't have that  
**[1:35:34]** so if there is no user ID in that case  
**[1:35:36]** we can immediately return new next  
**[1:35:39]** response and we can write  
**[1:35:42]** unauthorized like this and let's give it  
**[1:35:46]** a status uh which says unauthorized so  
**[1:35:50]** that would be 401 if I'm not mistaken  
**[1:35:54]** great and now that we have that let's  
**[1:35:56]** also extract our body so const body is  
**[1:35:59]** equal to await request. Json like this  
**[1:36:03]** and now from our body we are going to  
**[1:36:05]** confirm that we have what we require in  
**[1:36:08]** our store model so for that you can  
**[1:36:11]** check Prisma schema. Prisma let's see  
**[1:36:13]** what we need we need an ID but that is  
**[1:36:15]** automatically assigned we have we need  
**[1:36:18]** created ad but that is also  
**[1:36:19]** automatically assigned we also need  
**[1:36:21]** updated ad but that is also handled by  
**[1:36:23]** itself so we only need to check that we  
**[1:36:25]** are receiving these two Fields this one  
**[1:36:28]** name is received from this model right  
**[1:36:31]** here and the user ID is received from  
**[1:36:34]** clerk so we already handled what happens  
**[1:36:36]** if we don't have user ID so let's now  
**[1:36:38]** handle what happens if we don't have a  
**[1:36:40]** name before we do that let's D structure  
**[1:36:42]** our name so it's easier to work with so  
**[1:36:45]** we we are going to destructure name from  
**[1:36:46]** body great so if there is no name return  
**[1:36:50]** new next response  
**[1:36:53]** name is required and let's give this a  
**[1:36:56]** status of 400 like this perfect so now  
**[1:37:00]** we handled what happens if we don't have  
**[1:37:02]** enough information to create our store  
**[1:37:05]** but if we do let's go ahead and create  
**[1:37:08]** one con store is equal await Prisma DB  
**[1:37:11]** which you can import from at/ li/ Prisma  
**[1:37:14]** DB so we already did that for a test in  
**[1:37:16]** layout so you can do that right here I  
**[1:37:19]** separated it because this is a local  
**[1:37:21]** import great so a wait with Prisma db.  
**[1:37:25]** store. create like this and let's give  
**[1:37:28]** it a data object and let's pass in the  
**[1:37:31]** name and user ID and there we go that's  
**[1:37:34]** it this is going to create our store and  
**[1:37:37]** now let's just return next response.  
**[1:37:40]** Json store like this perfect so our  
**[1:37:45]** store sorry our API for creating a store  
**[1:37:48]** is now ready and now we can go back in  
**[1:37:52]** our  
**[1:37:54]** uh components models store model right  
**[1:37:57]** here so first thing I want to do is I  
**[1:38:00]** want to add uh a new state here so const  
**[1:38:04]** loading and set loading like that is  
**[1:38:07]** equal to use State BS and I imported use  
**[1:38:11]** state from react right here and I'm just  
**[1:38:13]** going to move that uh to the top great  
**[1:38:16]** now that I have this loading first thing  
**[1:38:19]** I want to do is assign which elements  
**[1:38:21]** are to be disabled one once our form is  
**[1:38:24]** loading so let's go ahead and let's find  
**[1:38:27]** our input and alongside placeholder  
**[1:38:30]** let's also give it a  
**[1:38:31]** disabled disabled like this uh my  
**[1:38:35]** apologies not disabled but loading I  
**[1:38:37]** just said that great and I'm just going  
**[1:38:40]** to collapse so you can see exactly uh  
**[1:38:43]** everything I have in this input and I  
**[1:38:45]** also want to disable both of my buttons  
**[1:38:47]** so I don't want user to be able to  
**[1:38:49]** cancel if we are loading and I also  
**[1:38:52]** don't want user to be be able to submit  
**[1:38:54]** again if I'm already loading great so  
**[1:38:58]** now all of our elements our interactive  
**[1:39:01]** elements are uh disabled if we are  
**[1:39:04]** submitting our form so now let's  
**[1:39:06]** actually do that but before we do that  
**[1:39:08]** we have to add one package called axios  
**[1:39:11]** so let's go ahead I'm going to shut this  
**[1:39:13]** down and write npm install axio like  
**[1:39:16]** this and I'm going to press enter and  
**[1:39:19]** then mpm run Dev again and I'm going to  
**[1:39:22]** refresh this if you shut down your  
**[1:39:24]** application please refresh again  
**[1:39:26]** otherwise your hot reload is not going  
**[1:39:27]** to uh start working again until you  
**[1:39:29]** refresh great so instead of console  
**[1:39:32]** logging this values let's remove that  
**[1:39:34]** and the comment and open a try and catch  
**[1:39:36]** block here so in the catch I'm going to  
**[1:39:39]** catch the error and for now I'm going to  
**[1:39:41]** conso log the error like this in the  
**[1:39:44]** finally block I'm going to turn set  
**[1:39:46]** loading to false which obviously means  
**[1:39:49]** that in the try the first thing I'm  
**[1:39:51]** going to do is set loading the true like  
**[1:39:54]** that and what I'm going to do is I'm  
**[1:39:56]** going to attempt uh to create a new  
**[1:39:59]** store so let's go ahead and write const  
**[1:40:02]** response is equal to await axus and I  
**[1:40:06]** imported axus from axus right here and  
**[1:40:09]** I'm going to move it uh to the top like  
**[1:40:12]** that along with Zod so axis. poost like  
**[1:40:15]** this and I'm going to write slash API SL  
**[1:40:18]** stores and I'm going to pass in values  
**[1:40:21]** from our form which is the name and if  
**[1:40:24]** you check the route that's exactly what  
**[1:40:26]** we expect so/ API SL stores we can  
**[1:40:30]** confirm that by going in our app folder  
**[1:40:33]** in our API folder SL stores route TS so  
**[1:40:37]** this is going to be the equivalent of SL  
**[1:40:39]** API SL stores that's why this is going  
**[1:40:42]** to work perfect and once this is done  
**[1:40:45]** let's go ahead and write console log  
**[1:40:48]** response. data like this perfect so what  
**[1:40:52]** I'm going to do now is I'm going to  
**[1:40:54]** expand this screen and I'm going to open  
**[1:40:56]** my inspect element uh right here I'm  
**[1:40:59]** going to refresh and I'm going to write  
**[1:41:01]** test- store and I'm going to click  
**[1:41:03]** continue you can see how my element is  
**[1:41:06]** disabled and there we go look at this  
**[1:41:09]** it's our created store we have the  
**[1:41:11]** created at date uh date Tim stamp we  
**[1:41:14]** have the new ID we have the name updated  
**[1:41:17]** that and the user ID so the logged in  
**[1:41:20]** user which created this store perfect  
**[1:41:23]** this is exactly what we wanted so what I  
**[1:41:26]** want to do now is I just want to find a  
**[1:41:28]** better way to handle errors so let's go  
**[1:41:31]** ahead and do that for that open your  
**[1:41:34]** terminal again I'm going to shut down  
**[1:41:35]** and write mpm install react-hot-loader  
**[1:41:53]** toast great I'm going to refresh one  
**[1:41:56]** more time and what I want to do now is I  
**[1:41:59]** want to add that toast uh to trigger  
**[1:42:02]** right here but before I do that I have  
**[1:42:04]** to create a toast provider and add it to  
**[1:42:07]** my layout so that's the trick we have to  
**[1:42:10]** do uh when using uh next 13 so let's go  
**[1:42:14]** ahead uh and let's find our providers so  
**[1:42:19]** in my app  
**[1:42:20]** folder uh where are there the Prov  
**[1:42:23]** providers and create toast D provider.  
**[1:42:26]** TSX uh right here and inside what you  
**[1:42:30]** are going to do is write use  
**[1:42:32]** client client at the top and we're going  
**[1:42:36]** to import toaster from react D hot-  
**[1:42:39]** toast so the package we just install and  
**[1:42:42]** expert cons toaster  
**[1:42:45]** provider all it's going to do is return  
**[1:42:49]** poster like this so it's a self closing  
**[1:42:52]** tag you don't have to write it like  
**[1:42:55]** that okay there we  
**[1:42:57]** go uh that's it great and now let's go  
**[1:43:01]** into uh our layout again so in app  
**[1:43:05]** folder inside layout. DSX and just above  
**[1:43:09]** model provider at the toast provider  
**[1:43:12]** like this so import toast Provider from  
**[1:43:15]** at/ providers toast Dash provider like  
**[1:43:19]** this and what we can do now is we can go  
**[1:43:21]** back into our components models store  
**[1:43:25]** model right here and instead of conso  
**[1:43:27]** logging the error we can actually  
**[1:43:29]** display a nice little error that  
**[1:43:31]** something went wrong so I'm going to  
**[1:43:32]** write toast. error something went wrong  
**[1:43:37]** like this perfect and of course we have  
**[1:43:40]** to import the toast from react hot toast  
**[1:43:42]** so import toast from react D hot- toast  
**[1:43:47]** like this perfect and we can do the same  
**[1:43:50]** thing here so toss. success store  
**[1:43:54]** created like this so let's go ahead uh  
**[1:43:57]** and let's check that now so whoops I'm  
**[1:44:01]** going to expand this I'm going to  
**[1:44:02]** refresh my page I'm going to write test  
**[1:44:05]** store 2 continue and we should get a  
**[1:44:09]** nice little message right here perfect  
**[1:44:11]** now let's go ahead and try and throw an  
**[1:44:13]** error so I'm going to  
**[1:44:15]** throw new error  
**[1:44:18]** here like this you don't have to do this  
**[1:44:21]** but I just want to demonstrate a little  
**[1:44:22]** bit  
**[1:44:24]** and there we go you can see how nicely  
**[1:44:26]** we handled the errors now perfect so  
**[1:44:28]** what we're going to do next we are going  
**[1:44:30]** to use this response ID to uh reroute to  
**[1:44:35]** redirect to a new structure to a new  
**[1:44:37]** group route which I talked about called  
**[1:44:40]** dashboard and then we can slowly start  
**[1:44:42]** to implement our navigation bar which is  
**[1:44:44]** going to load all of the stores we just  
**[1:44:47]** created and then we're going to create  
**[1:44:49]** the settings form from where we will be  
**[1:44:51]** able to delete the store  
**[1:44:53]** perfect great great job you added some  
**[1:44:56]** crucial things in this project which  
**[1:44:58]** we're going to reuse uh throughout the  
**[1:45:00]** rest of this  
**[1:45:02]** tutorial so now that we have some stores  
**[1:45:05]** in the database what we can do is we can  
**[1:45:07]** create our organizational folder for  
**[1:45:10]** dashboard so let's go ahead inside the  
**[1:45:13]** app folder right here I'm going to close  
**[1:45:15]** everything else and let's just collapse  
**[1:45:17]** everything I'm going to create a new  
**[1:45:19]** folder and in parenthesis I'm going to  
**[1:45:21]** write dashboard like  
**[1:45:24]** this great now inside this dashboard  
**[1:45:28]** what I'm going to do is I'm going to  
**[1:45:30]** create a new  
**[1:45:31]** folder store ID like this so inside my  
**[1:45:36]** dashboard I created a new folder in  
**[1:45:39]** square brackets store ID so this is a  
**[1:45:42]** convention in next 13 meaning that this  
**[1:45:45]** route needs to have a store ID and now  
**[1:45:49]** inside of that I'm going to create a new  
**[1:45:51]** file called layout  
**[1:45:53]** DSX like this great and now inside let's  
**[1:45:58]** go ahead and write export default  
**[1:46:01]** asynchronous function dashboard layout  
**[1:46:04]** like that it's going to accept children  
**[1:46:07]** and it's going to accept parms parms are  
**[1:46:10]** what this store ID uh uh value will be  
**[1:46:15]** stored in so let's go ahead and give it  
**[1:46:18]** uh those so not comma but uh this great  
**[1:46:21]** so children is a type of react. react  
**[1:46:24]** node and params are a type of object  
**[1:46:28]** which stores store ID which is a type of  
**[1:46:31]** string like that and then you can just  
**[1:46:34]** open this function great so first let's  
**[1:46:37]** see if we are logged in so const user ID  
**[1:46:42]** Al which you can import from at clerk SL  
**[1:46:45]** nextjs like that if there is no user  
**[1:46:50]** ID in that case redirect which is  
**[1:46:53]** imported from next SLS server but I'm  
**[1:46:55]** getting this weird import so I'm going  
**[1:46:57]** to write it manually so import  
**[1:47:00]** redirect from sorry next SL navigation  
**[1:47:05]** like this and you can just go ahead and  
**[1:47:08]** write  
**[1:47:09]** redirect Das SL sign- in like this  
**[1:47:13]** perfect and now if we have the user ID  
**[1:47:17]** that means that in this dashboard layout  
**[1:47:20]** which in the URL is going to have the  
**[1:47:21]** store ID we can actually fetch the store  
**[1:47:25]** and see if it exists so cons store is  
**[1:47:28]** equal to  
**[1:47:29]** await Prisma DB which you can import  
**[1:47:33]** from at/ li/ Prisma DB just like that  
**[1:47:37]** and go ahead and write do store. find  
**[1:47:40]** first so we are going to load the first  
**[1:47:43]** store with this ID where ID is params  
**[1:47:48]** that store ID and where user ID is equal  
**[1:47:52]** to user so you can either write that  
**[1:47:54]** like this or you can use the shorthand  
**[1:47:57]** like this perfect and now I'm going to  
**[1:48:00]** check if by chance this store doesn't  
**[1:48:03]** exist because technically user can write  
**[1:48:06]** whatever they want inside of this store  
**[1:48:09]** ID they can write 1 2 3 4 so we have to  
**[1:48:12]** check that this store actually exists so  
**[1:48:15]** if there is no store in that case we're  
**[1:48:19]** going to redirect to slash like this  
**[1:48:23]** otherwise we're going to return we're  
**[1:48:26]** going to open a fragment and for now I'm  
**[1:48:29]** going to create a div and I'm just going  
**[1:48:30]** to say this will be a Novar for now it's  
**[1:48:35]** just an empty div and below that I'm  
**[1:48:37]** going to render the children like this  
**[1:48:40]** perfect so now that I have that what I'm  
**[1:48:43]** going to do is I'm going to go ahead and  
**[1:48:46]** create my routes folder so another  
**[1:48:49]** organizational folder so go ahead and  
**[1:48:51]** write parentheses like this  
**[1:48:53]** and I switched my keyboard layout again  
**[1:48:55]** so just a second so in your store ID  
**[1:48:59]** create a new folder called for some  
**[1:49:02]** reason I cannot write parentheses just a  
**[1:49:05]** second I have to resolve  
**[1:49:06]** this so inside store ID create a new  
**[1:49:10]** folder called uh routes like this and  
**[1:49:14]** inside create a new file page. TSX like  
**[1:49:18]** this great and now that you have that uh  
**[1:49:21]** well for now you you can just name it  
**[1:49:24]** dashboard page so I'm going to write a  
**[1:49:26]** shorthand dashboard page like this and  
**[1:49:29]** all it's going to do is it's going to  
**[1:49:32]** write a div saying this is a dashboard  
**[1:49:36]** like this  
**[1:49:38]** perfect great and now what I want to do  
**[1:49:41]** so I have this dashboard grouping ready  
**[1:49:44]** I have the store ID folder I have my  
**[1:49:47]** layout which is inside of the store ID  
**[1:49:49]** right here which is going to check for  
**[1:49:52]** authentic  
**[1:49:53]** and for the existing store and now what  
**[1:49:55]** I want to do is I want to modify uh the  
**[1:49:58]** layout of this root right here which  
**[1:50:00]** right now doesn't exist so since we're  
**[1:50:02]** going to change uh this layout I'm going  
**[1:50:05]** to shut down my application for now so  
**[1:50:07]** make sure that this isn't running so you  
**[1:50:09]** don't run into any problems great now  
**[1:50:12]** let's go ahead and write a new file  
**[1:50:14]** called layout. DSS inside of this root  
**[1:50:18]** right here so go ahead and write export  
**[1:50:21]** default s synchronous function setup lay  
**[1:50:25]** layout like this and it's going to  
**[1:50:28]** accept children and children are a type  
**[1:50:31]** of  
**[1:50:32]** react react node like that perfect so go  
**[1:50:37]** ahead uh and open this function right  
**[1:50:40]** here and let's also extract our user ID  
**[1:50:43]** the same way we did that in the  
**[1:50:45]** dashboard layout so from out and you can  
**[1:50:48]** import out uh from clerks let's add that  
**[1:50:52]** to the top import out from clerk nextjs  
**[1:50:57]** perfect if there is no user ID we are  
**[1:51:00]** going to do the same thing we are going  
**[1:51:02]** to  
**[1:51:03]** redirect from next SL navigation to sl-  
**[1:51:08]** sign- in like this perfect otherwise  
**[1:51:12]** let's go ahead and let's find the first  
**[1:51:14]** active store our user has so in this  
**[1:51:18]** layout right here in root we don't have  
**[1:51:20]** the store ID so there is no specific  
**[1:51:22]** specific store we have to load we are  
**[1:51:24]** just going to attempt to load the first  
**[1:51:26]** one so that's how we are going to check  
**[1:51:29]** uh whether we're going to redirect the  
**[1:51:31]** user to these dashboard routes or if we  
**[1:51:35]** are going to keep the user inside the  
**[1:51:37]** rout and show the model to create a  
**[1:51:40]** first store so that's why we did this  
**[1:51:43]** organization great now let's write con  
**[1:51:46]** store is equal to await Prisma DB which  
**[1:51:49]** you can import from at/ li/ Prisma DB  
**[1:51:52]** I'm going to separate the Imports like  
**[1:51:54]** that store. find first like this  
**[1:51:58]** where user ID is equal to user ID like  
**[1:52:02]** this or you can use the shorthand like  
**[1:52:05]** that perfect and if there is a store in  
**[1:52:09]** that case you're going to redirect now  
**[1:52:11]** open template literals or back ticks so  
**[1:52:14]** these are not your normal ticks these  
**[1:52:17]** are back taks make sure you use those  
**[1:52:19]** and write slash and open special object  
**[1:52:22]** store. ID so are you getting what we're  
**[1:52:26]** doing here we're loading the first store  
**[1:52:29]** available with currently logged in user  
**[1:52:31]** and then if that store exists we're  
**[1:52:34]** going to redirect to slash store ID what  
**[1:52:38]** route is that well this one store ID and  
**[1:52:42]** then we're going to get redirected to  
**[1:52:43]** the dashboard the dashboard layout is  
**[1:52:45]** going to confirm again that that store  
**[1:52:48]** ID exists in combination to the  
**[1:52:50]** currently logged in user if it doesn't  
**[1:52:52]** by any chance it's going to return back  
**[1:52:54]** to the rout if it does it's going to  
**[1:52:57]** render the navigation bar and the  
**[1:52:59]** children great that's exactly what we  
**[1:53:01]** want perfect so if the store exists we  
**[1:53:05]** are going to redirect to the dashboard  
**[1:53:07]** otherwise we're going to just return a  
**[1:53:10]** fragment like this and children like  
**[1:53:13]** that perfect and before we run the  
**[1:53:16]** application we have to reorganize this a  
**[1:53:18]** little bit so inside of my root folder  
**[1:53:21]** I'm going to create a new folder folder  
**[1:53:23]** called routes again and I'm just going  
**[1:53:25]** to go ahead uh and copy everything from  
**[1:53:28]** page that or you can just drag and drop  
**[1:53:30]** uh route inside like this great and I  
**[1:53:34]** just want to bring your attention to  
**[1:53:35]** something so what happened I dragged and  
**[1:53:37]** dropped my page. TSX inside the routes  
**[1:53:40]** folder and now in my tab right here I  
**[1:53:43]** have this weird file which I never seen  
**[1:53:46]** before and it says that it's  
**[1:53:48]** unsaved that file is fromex folder which  
**[1:53:52]** which is the cache you can fix this very  
**[1:53:55]** easily go inside that file click save  
**[1:53:58]** and that's it if you suspect that you  
**[1:54:01]** did this wrong you can always just  
**[1:54:03]** remove the whole next folder that's it  
**[1:54:05]** and it's going to get regenerated again  
**[1:54:07]** when you run uh npm runev if you didn't  
**[1:54:11]** get that notification that you have an  
**[1:54:13]** unsaved file just continue but what I  
**[1:54:16]** did I dragged and dropped the existing  
**[1:54:19]** page from the root folder into the  
**[1:54:20]** routes and that triggered that next  
**[1:54:23]** cache to be updated so I had to manually  
**[1:54:26]** save that file so it's important that  
**[1:54:29]** you save that otherwise uh you're  
**[1:54:32]** probably not going to get uh this  
**[1:54:34]** structure working as intended but if you  
**[1:54:37]** cannot see any label for anything saying  
**[1:54:40]** unsaved you're good to go for  
**[1:54:42]** precautions you can remove that next  
**[1:54:44]** folder and just don't worry about it  
**[1:54:46]** it's going to get generated again uh  
**[1:54:48]** next time we run mpm run Dev great and  
**[1:54:52]** now inside of this routes page. DSX uh  
**[1:54:56]** one thing I just want to change is we  
**[1:54:58]** don't have to return absolutely anything  
**[1:55:00]** here I'm just going to return null like  
**[1:55:02]** this so I only want to use this setup  
**[1:55:04]** page to trigger the model great now I  
**[1:55:09]** think that we are ready to start the  
**[1:55:11]** project so in my terminal I'm going to  
**[1:55:13]** run mpm run Dev like this and I'm going  
**[1:55:16]** to refresh my page and you can see that  
**[1:55:20]** folder I deleted it's right back back  
**[1:55:22]** here perfect so let's look at the flow  
**[1:55:25]** what's happening with our application  
**[1:55:27]** right now there we go see it says this  
**[1:55:29]** will be a Novar and this is a dashboard  
**[1:55:31]** and look at the ID I can see the exact  
**[1:55:34]** store ID right here so what happened  
**[1:55:38]** well inside of my app folder the first  
**[1:55:41]** thing the application saw was this  
**[1:55:43]** layout. DSX which renders the children  
**[1:55:47]** by default since we did not Define any  
**[1:55:49]** routes we just typed logol 3000 like  
**[1:55:52]** this the default route that was  
**[1:55:55]** activated was not out it was not  
**[1:55:57]** dashboard it was a rout right here in  
**[1:56:01]** this layout what we did was we checked  
**[1:56:03]** for the currently active user since  
**[1:56:06]** there was an active user we did not  
**[1:56:08]** redirect so we went further and we  
**[1:56:11]** checked if this logged in user has any  
**[1:56:14]** stores created and if it did we  
**[1:56:17]** redirected to the dashboard so then we  
**[1:56:20]** went into the dashboard let's see what's  
**[1:56:23]** happened in the dashboard so we  
**[1:56:25]** redirected to slash store ID and here we  
**[1:56:27]** have the folder accepting that store ID  
**[1:56:31]** and that folder has a layout so inside  
**[1:56:33]** we did the very same thing we checked if  
**[1:56:36]** there is a user ID there was so no need  
**[1:56:39]** for this redirect and then we attempted  
**[1:56:42]** to load the store with an ID that was  
**[1:56:45]** passed from this redirect in the root  
**[1:56:48]** folder and then we use that in  
**[1:56:51]** combination with user ID to finally  
**[1:56:53]** confirm yes this store definitely exists  
**[1:56:57]** so that's why we did not redirect back  
**[1:56:59]** to the rout instead we rendered this  
**[1:57:02]** will be a nbar and the children which  
**[1:57:05]** are in routes page. DSX saying this is a  
**[1:57:09]** dashboard and there we go that's how we  
**[1:57:12]** created uh our uh system to always  
**[1:57:17]** ensure that there is at least one store  
**[1:57:20]** that user has created before showing the  
**[1:57:22]** navigation bar before showing any  
**[1:57:25]** statistics before showing any tabs for  
**[1:57:28]** settings or products or categories or  
**[1:57:30]** colors perfect great and now I want to  
**[1:57:34]** show you how to reset your entire  
**[1:57:37]** database so you can see right now  
**[1:57:40]** there's not much we can do here right I  
**[1:57:42]** cannot delete the except if I go in  
**[1:57:44]** Planet scale and run some SQL queries I  
**[1:57:47]** cannot delete this so I want to show you  
**[1:57:49]** a way to reset your entire database  
**[1:57:51]** using Prisma so I'm going to shut down  
**[1:57:53]** your application and I highly recommend  
**[1:57:55]** you do the same uh and go ahead and run  
**[1:57:58]** npx Prisma migrate reset so this is what  
**[1:58:02]** we're going to run npx Prisma migrate  
**[1:58:05]** reset this is going to delete your  
**[1:58:07]** entire database you can see the warning  
**[1:58:10]** right here it's asking us if we are sure  
**[1:58:12]** all data will be lost and we are going  
**[1:58:14]** to do this a couple of times throughout  
**[1:58:16]** our project so until your project is  
**[1:58:19]** finished make sure that you don't put  
**[1:58:21]** anything in database that you're not  
**[1:58:23]** ready to lose and just press yes there  
**[1:58:26]** we go and you can press enter and there  
**[1:58:29]** we go database reset successful and now  
**[1:58:33]** what you have to do is run npx Prisma  
**[1:58:35]** generate again and then you can go ahead  
**[1:58:39]** and run npx Prisma DB push so I'm going  
**[1:58:42]** to npx Prisma DB push so you have to  
**[1:58:46]** push everything again because our  
**[1:58:47]** database has been completely  
**[1:58:49]** removed there we go it's back again and  
**[1:58:52]** now let's go ahead and try our locol  
**[1:58:56]** 3000 again oh we can actually try and  
**[1:58:59]** run it first that would be a good idea  
**[1:59:01]** so npm run  
**[1:59:03]** Dev and I'm just going to uh increase  
**[1:59:07]** the size of this screen right here and  
**[1:59:10]** let's see what happens now so I'm just  
**[1:59:12]** going to wait a second and there we go  
**[1:59:15]** now we have the create store back and if  
**[1:59:18]** I try and manually write an ID for  
**[1:59:20]** example I'm trying to yes a store ID you  
**[1:59:23]** can see that I'm redirected back because  
**[1:59:26]** that store does not exist so one more  
**[1:59:29]** thing we have to fix here right now if I  
**[1:59:31]** create a new store I'm not going to get  
**[1:59:34]** redirected to the dashboard and that's  
**[1:59:36]** something I want to do so let's resolve  
**[1:59:39]** that let's go back into our components  
**[1:59:42]** models store model right here and as I  
**[1:59:46]** said we're going to use this response  
**[1:59:48]** which holds the newly created store ID  
**[1:59:51]** and again again all we have to do is we  
**[1:59:53]** have to redirect to dashboard store ID  
**[1:59:57]** so user can see the actual dashboard so  
**[2:00:00]** go back into store model right here and  
**[2:00:03]** you can actually remove this toast.  
**[2:00:05]** success so we're only going to catch the  
**[2:00:07]** error right here because we're going to  
**[2:00:09]** do an immediate redirect so there is  
**[2:00:11]** simply no need uh for us uh to show any  
**[2:00:15]** uh to show any uh success  
**[2:00:18]** messages so go ahead and write when  
**[2:00:22]** window. location.  
**[2:00:25]** assign open backx slash open a special  
**[2:00:30]** object  
**[2:00:31]** response.data  
**[2:00:33]** doid like that now you might be  
**[2:00:35]** wondering why am I using window.  
**[2:00:37]** location. assign and why am I not using  
**[2:00:40]** the router from next navigation that is  
**[2:00:43]** because window.location assign is going  
**[2:00:46]** to do a complete Refresh on our page  
**[2:00:50]** meaning that I uh meaning that this webs  
**[2:00:53]** sorry this store that I just created  
**[2:00:55]** after this refresh is going to be 100%  
**[2:00:59]** loaded in the database but if I use the  
**[2:01:02]** router at least in my case what happened  
**[2:01:04]** was there was specific cases where the  
**[2:01:07]** database was simply not ready the data  
**[2:01:09]** was not in sync and I kind of got stuck  
**[2:01:13]** well I didn't get stuck but the model  
**[2:01:15]** was open in the dashboard and I just  
**[2:01:17]** didn't like how that user experience  
**[2:01:19]** felt so I feel like this is a better  
**[2:01:21]** solution for now so let's go ahead and  
**[2:01:24]** attempt this now I'm going to refresh  
**[2:01:25]** this and I'm going to create a new store  
**[2:01:27]** called test- st-3 even though you can  
**[2:01:30]** write you can write whatever you want  
**[2:01:32]** the names are not unique and click  
**[2:01:34]** continue and let's see if now we are  
**[2:01:36]** going to get redirected there we go we  
**[2:01:38]** are now redirected if I refresh I stay  
**[2:01:41]** here if I remove the ID from the URL I  
**[2:01:43]** get back to that ID perfect this is  
**[2:01:46]** exactly what we want and if you want to  
**[2:01:50]** you can go ahead and play in side  
**[2:01:52]** dashboard page. DSX right here let's go  
**[2:01:55]** ahead and see how we can still access  
**[2:01:58]** this store ID so what I'm going to do  
**[2:02:00]** here is I'm going to  
**[2:02:02]** write interface  
**[2:02:05]** dashboard page props you didn't have to  
**[2:02:08]** do this this is just for an example so  
**[2:02:11]** we have a store ID of string let's say  
**[2:02:14]** that here so react at FC dashboard page  
**[2:02:17]** props this is going to be a synchronous  
**[2:02:19]** and uh what sorry as  
**[2:02:22]** see like this let's destructure the  
**[2:02:25]** params like this and I'm going to go and  
**[2:02:28]** attempt to load the store so con store  
**[2:02:31]** is equal await Prisma DB from ATL Prisma  
**[2:02:36]** db. find sorry. store. find  
**[2:02:41]** First and I'm going to write where store  
**[2:02:44]** ID sorry ID is equal to parents. store  
**[2:02:47]** ID like that and then I'm going to  
**[2:02:50]** write active store is equal to store.  
**[2:02:55]** name like that and we don't have to put  
**[2:02:58]** uh this sign and let's just add a  
**[2:03:00]** question mark like this and I'm going to  
**[2:03:03]** refresh and there we go so the active  
**[2:03:05]** store is test- store das3 perfect this  
**[2:03:10]** is exactly what we wanted to do so in  
**[2:03:13]** the next part we are going to create a  
**[2:03:14]** navigation bar which is going to hold  
**[2:03:16]** our store switcher so from there we will  
**[2:03:20]** be able to change our active dashboard  
**[2:03:23]** store ID with other stores we created  
**[2:03:27]** and it's also going to be able to  
**[2:03:29]** trigger the model that's what I was  
**[2:03:32]** talking about that's why we created the  
**[2:03:34]** provider for the models and a twoand  
**[2:03:36]** store so we can trigger them from  
**[2:03:38]** multiple places at once great great  
**[2:03:43]** job let's continue and let's create our  
**[2:03:46]** navigation bar so where we left off last  
**[2:03:49]** time was this dashboard page in here I  
**[2:03:52]** called the first store using the param  
**[2:03:54]** store ID and I printed out the store  
**[2:03:56]** name right here and I told you that you  
**[2:03:58]** don't have to write this since yes we  
**[2:04:00]** are going to modify the dashboard page  
**[2:04:02]** in the future but for now I am going to  
**[2:04:04]** leave it here so if you want to you can  
**[2:04:06]** pause the screen and write this exact  
**[2:04:09]** query so call the Prisma import the  
**[2:04:11]** Prisma and add the interface to the  
**[2:04:13]** dashboard page so you have the active  
**[2:04:15]** store the same way that I do so what  
**[2:04:17]** we're going to do now is we're going to  
**[2:04:19]** turn this text this will be a Novar into  
**[2:04:22]** an actual navbar so in order to do that  
**[2:04:24]** first let's go into our dashboard folder  
**[2:04:28]** right here inside store ID and select  
**[2:04:31]** layout. DSX right here and instead of  
**[2:04:34]** rendering a div which says this will be  
**[2:04:36]** AAR let's actually write Navar like this  
**[2:04:39]** which is going to be a self-closing tag  
**[2:04:42]** of course we going to get an error once  
**[2:04:44]** you save because Navar does not exist so  
**[2:04:47]** let's go into our components folder and  
**[2:04:50]** not inside UI but outside of the  
**[2:04:53]** components create a new file called navb  
**[2:04:55]** bar. DSX like this the reason I'm not  
**[2:04:59]** putting it inside the UI folder is  
**[2:05:01]** because it's not really a reusable  
**[2:05:02]** component this is just a component for  
**[2:05:05]** one specific layout that we have and  
**[2:05:08]** it's it doesn't really match The Logical  
**[2:05:10]** structure to put it here with all our  
**[2:05:11]** other reusable components so inside this  
**[2:05:14]** Novar let's just quickly fix that error  
**[2:05:17]** so I'm using this short hand this is an  
**[2:05:19]** ex extension called um uh react simple  
**[2:05:22]** Snippets so you can install that if you  
**[2:05:24]** want so Novar right here and a div which  
**[2:05:28]** is now going to say this is a component  
**[2:05:30]** knobb bar like this and we don't need a  
**[2:05:33]** semicolon at the end great and now we  
**[2:05:35]** can go back in our layout. DSX and we  
**[2:05:38]** can actually uh try and import this so  
**[2:05:41]** let's go ahead oh and one thing I want  
**[2:05:44]** to change uh in my Navar if you want to  
**[2:05:47]** um you can actually export the constant  
**[2:05:50]** you don't have to export default but you  
**[2:05:52]** know what I'm actually going to keep it  
**[2:05:53]** this way I think it's simpler all right  
**[2:05:56]** so now let's go right here and add  
**[2:05:58]** import Novar  
**[2:06:00]** from add/ components Navar like this  
**[2:06:04]** lowercase Navar great and now you see  
**[2:06:06]** the new text this is a component knv bar  
**[2:06:09]** like this perfect and now that we have  
**[2:06:12]** that we can go ahead and start  
**[2:06:13]** developing this so let's go ahead and  
**[2:06:15]** let's add a class name to this div right  
**[2:06:18]** here let's give it a border bottom  
**[2:06:21]** that's the first thing and now you can  
**[2:06:22]** see I'm going to zoom in you can see how  
**[2:06:24]** I have this little border right here  
**[2:06:26]** which clearly separates the rest of the  
**[2:06:28]** content and I'm going to remove this  
**[2:06:30]** text for now and I'm going to create a  
**[2:06:32]** new div and I'm going to give here a  
**[2:06:34]** class name of flex  
**[2:06:37]** h-6 items D Center and PX D4 like this  
**[2:06:44]** great so now you can see how my Navar  
**[2:06:46]** has a specific height of 16 the items  
**[2:06:50]** will be centered meaning they will be  
**[2:06:51]** aligned uh because by default Flex uses  
**[2:06:55]** the row system which means uh in  
**[2:06:57]** combination with items Center each item  
**[2:07:00]** that I have inside is going to be  
**[2:07:01]** aligned by the center where my cursor is  
**[2:07:05]** going right now great and now what we're  
**[2:07:08]** going to do here is we're going to add a  
**[2:07:10]** div and for now I'm going to write this  
**[2:07:13]** will be a store  
**[2:07:15]** switcher like this now I have a text  
**[2:07:18]** here so this is where I'm going to add  
**[2:07:20]** the button to switch my stores great uh  
**[2:07:25]** and below that we're going to create a  
**[2:07:27]** new div and inside we are going to say  
**[2:07:30]** uh this will be the routes right here so  
**[2:07:34]** just next to our switcher we're going to  
**[2:07:36]** have the routes like that and now let's  
**[2:07:40]** go ahead and let's add another div like  
**[2:07:44]** this with a class name of ml- AO meaning  
**[2:07:49]** that it's going to be moved all the way  
**[2:07:51]** to the right because we adding the  
**[2:07:53]** margin to the left so giving it some  
**[2:07:56]** space from that side give it a flex  
**[2:07:58]** value and items D Center like that and  
**[2:08:02]** let's also give it a space- x-4 meaning  
**[2:08:05]** that all of the items inside are going  
**[2:08:07]** to have a bit of spacing between them  
**[2:08:10]** and the only component we can actually  
**[2:08:11]** add inside for now uh is the user button  
**[2:08:14]** from clerk nextjs so that's something we  
**[2:08:17]** already experimented with great and now  
**[2:08:19]** you can see that I have my button for  
**[2:08:21]** the currently logged in user inside and  
**[2:08:23]** let's give it an important prop after  
**[2:08:26]** sign out URL go to slash like this great  
**[2:08:31]** and now that we have this let's actually  
**[2:08:34]** go ahead and let's create uh our routes  
**[2:08:37]** component right here so for that I'm  
**[2:08:40]** going to replace this div right here and  
**[2:08:42]** I'm going to call this main knob like  
**[2:08:45]** this uh of course we are going to get an  
**[2:08:47]** error because it does not exist so let's  
**[2:08:49]** go ahead and inside the components  
**[2:08:51]** folder create a new file main dn. DSX  
**[2:08:56]** like this let's mark this as use client  
**[2:08:59]** like that and let's write export  
**[2:09:01]** function main nov like this it's going  
**[2:09:05]** to accept props of class name and  
**[2:09:08]** whatever else we pass  
**[2:09:10]** inside it's going to have a type of  
**[2:09:13]** react. HTML attributes like this open  
**[2:09:17]** pointy brackets and write HTML element  
**[2:09:20]** like that  
**[2:09:21]** great and you can go ahead and open the  
**[2:09:23]** function just like that perfect and now  
**[2:09:27]** inside what I'm going to do is I'm just  
**[2:09:29]** going to quickly return a paragraph main  
**[2:09:32]** navigation like that so we can go back  
**[2:09:34]** into our navb bar. DSX and import uh  
**[2:09:38]** this from components so go ahead and  
**[2:09:40]** import so you have to destruct this  
**[2:09:42]** because we exported the constant or the  
**[2:09:45]** function in this case so we cannot use  
**[2:09:48]** uh main nav instead we have to use or uh  
**[2:09:52]** the destructed main nav like this from  
**[2:09:56]** do/ Main nav but uh I don't like it with  
**[2:10:00]** a DOT instead I'm going to use  
**[2:10:02]** components just to stay consistent and  
**[2:10:05]** now after I save you can see that I have  
**[2:10:07]** this main navigation text right here  
**[2:10:10]** which comes from this component uh right  
**[2:10:12]** here and while we are in the navb bar.  
**[2:10:14]** DSX let's go ahead and add this a class  
**[2:10:17]** name uh of  
**[2:10:19]** MX-6 and if if you save nothing will  
**[2:10:22]** change because we have not found a way  
**[2:10:24]** to pass this class name prop to our  
**[2:10:26]** element right here so that's what we are  
**[2:10:28]** going to uh do right now so go ahead and  
**[2:10:30]** remove this paragraph and let's use a  
**[2:10:33]** nav attribute like here let's go ahead  
**[2:10:36]** and write class name like this open an  
**[2:10:39]** object and write CN and you can import  
**[2:10:42]** CN from at/ li/ so that's something  
**[2:10:45]** that's been added by shat CN UI and  
**[2:10:48]** using this Library we can actually merge  
**[2:10:50]** multiple class names so we're going to  
**[2:10:52]** write some default class names here  
**[2:10:54]** first and that's going to be Plex items  
**[2:10:56]** D Center space- x-4 LG space-  
**[2:11:01]** X-6 and after that write a comma and go  
**[2:11:04]** ahead and write class name like this so  
**[2:11:07]** that is going to merge the class name we  
**[2:11:09]** passed along with this default class  
**[2:11:11]** names right here great and now what I'm  
**[2:11:14]** going to do inside is I'm going to  
**[2:11:17]** iterate over the routes that we are  
**[2:11:19]** going to have the problem is we don't  
**[2:11:21]** have any routes yet so let's go ahead  
**[2:11:24]** and add them so write a constant routes  
**[2:11:27]** like this and open uh an empty object  
**[2:11:31]** and while we are here let's also add uh  
**[2:11:33]** our path name and our params so cons  
**[2:11:36]** path name is equal to use path name from  
**[2:11:39]** next navigation and const params is  
**[2:11:42]** equal to use params from next navigation  
**[2:11:45]** as well and I'm just going to separate  
**[2:11:47]** this inputs like that and now we can go  
**[2:11:49]** ahead and create objects inside of these  
**[2:11:52]** routes which are going to be using the  
**[2:11:55]** path name and the params so what I want  
**[2:11:57]** to write first is the settings uh  
**[2:12:00]** navigation because that's the only thing  
**[2:12:02]** we can control right now so we have the  
**[2:12:04]** store model in our database meaning that  
**[2:12:06]** we can create a form in the settings  
**[2:12:08]** which is going to be able to update that  
**[2:12:10]** very same store and remove it so go  
**[2:12:13]** ahead and write HRA like this go ahead  
**[2:12:16]** and open uh  
**[2:12:18]** backck Slash and go ahead and open on  
**[2:12:22]** special Object par. Store ID because we  
**[2:12:26]** are uh using this m navigation bar and  
**[2:12:29]** NV bar inside of the dashboard layout  
**[2:12:32]** right here which has the store ID so  
**[2:12:36]** this layout uses the Navar meaning that  
**[2:12:38]** regardless of the fact that our Navar in  
**[2:12:41]** this case main nav is inside this  
**[2:12:43]** components folder where it's used we'll  
**[2:12:45]** define whether we can find the store ID  
**[2:12:48]** in the parameters and we can so we can  
**[2:12:50]** use it right here so the HRI is going to  
**[2:12:53]** be slash this special Object perm. Store  
**[2:12:57]** ID slash settings so this way when we  
**[2:13:00]** click on the link we can ensure that the  
**[2:13:02]** settings which are going to be loaded  
**[2:13:04]** are only going to be for that specific  
**[2:13:06]** active store great and now that we have  
**[2:13:09]** that let's give it a label of settings  
**[2:13:12]** like that and let's give it an active  
**[2:13:14]** prop which is path name is identical to  
**[2:13:19]** open back again and this very same route  
**[2:13:22]** so parms that's store ID slash settings  
**[2:13:26]** like that perfect and now we can use  
**[2:13:29]** this routes array to iterate over it  
**[2:13:32]** inside of this navigation bar right here  
**[2:13:35]** so open uh uh curly brackets and write  
**[2:13:38]** routes do sorry routes. map so you're  
**[2:13:43]** going to get the individual route right  
**[2:13:44]** here and you can immediately return a  
**[2:13:47]** link component from next slash link so  
**[2:13:50]** make sure you import link from next SL  
**[2:13:52]** link uh like that and inside of that  
**[2:13:56]** link you're going to render route. label  
**[2:13:59]** which is this text settings right here  
**[2:14:02]** and now we have to give some attributes  
**[2:14:04]** to this link uh component so first let's  
**[2:14:07]** give it a key of something unique in our  
**[2:14:10]** case that is going to be the href so  
**[2:14:12]** route. href like that let's give it an  
**[2:14:15]** href which is also route. href and let's  
**[2:14:19]** give it a class name which is also going  
**[2:14:22]** to be dynamic so open CN like this and  
**[2:14:24]** in the first string I'm going to write  
**[2:14:26]** some default classes so text- smm font D  
**[2:14:30]** medium  
**[2:14:32]** transition Das colors and hover text-  
**[2:14:36]** primary like this and now you can see  
**[2:14:39]** how I have my settings right here and  
**[2:14:42]** I'm going to add a comma and in the  
**[2:14:44]** second parameter of this CN U I'm going  
**[2:14:47]** to add a conditional so if route is  
**[2:14:50]** active  
**[2:14:52]** in that case I'm going to add a a class  
**[2:14:54]** name text- black and on dark mode it's  
**[2:14:57]** going to be text- white because uh in  
**[2:15:01]** dark mode our background is going to be  
**[2:15:03]** uh dark so we have to add a light text  
**[2:15:06]** to notice that this is active otherwise  
**[2:15:09]** we're going to write text- muted D  
**[2:15:13]** foreground like this great and now you  
**[2:15:16]** can see that when I hover on my settings  
**[2:15:18]** it gets a nice little effect and later  
**[2:15:20]** when we click on it it's going to get uh  
**[2:15:23]** activated and stay like this even when  
**[2:15:25]** we don't hover if you try now you're  
**[2:15:27]** going to get a 404 because this uh uh  
**[2:15:30]** URL does not exist yet great so we have  
**[2:15:34]** that done and we're going to play around  
**[2:15:36]** with the settings later but for now what  
**[2:15:39]** I want to do is I want to add the actual  
**[2:15:41]** store switcher  
**[2:15:44]** component so in order to continue doing  
**[2:15:47]** this I want you to go to shaten UI right  
**[2:15:50]** here and what we are going to build is a  
**[2:15:52]** form of combo box right here so it's  
**[2:15:55]** going to look something like this we'll  
**[2:15:56]** be able to search and we'll be able to  
**[2:15:58]** select and we will see what is actively  
**[2:16:01]** selected now uh combo box is one of the  
**[2:16:04]** components in chat cnii which cannot be  
**[2:16:06]** installed individually instead you have  
**[2:16:09]** to add the popover and the command so  
**[2:16:11]** it's going to be a composition of these  
**[2:16:14]** two components and then you can either  
**[2:16:16]** follow the instructions right here but  
**[2:16:19]** we're going to do something a little bit  
**[2:16:21]** different so we're not going to copy  
**[2:16:22]** this but if you want to you can just  
**[2:16:24]** copy it from here so first thing we have  
**[2:16:26]** to do is we have to install the popover  
**[2:16:28]** and the command components so let's  
**[2:16:30]** click on popover right here or find it  
**[2:16:33]** um in this sidebar right here and let's  
**[2:16:36]** add npx Shad cn- UI at latest at popover  
**[2:16:40]** so I'm going to click copy and npm I'm  
**[2:16:43]** going to open my terminal right here I  
**[2:16:45]** will shut down the application and there  
**[2:16:47]** we go you can see the command npx shat  
**[2:16:50]** CN I uh Shad cn- UI at latest at popover  
**[2:16:55]** and press enter like this just press yes  
**[2:16:59]** for this and it's going to install the  
**[2:17:01]** popover and once that is done go ahead  
**[2:17:05]** and find the command uh component which  
**[2:17:09]** is also in the sidebar right here and  
**[2:17:13]** there we go another command we need so  
**[2:17:15]** MTX shat cn- latest at command I'm going  
**[2:17:18]** to copy that as well and I can paste it  
**[2:17:21]** here so npx shat cn-ii at latest at  
**[2:17:25]** command and press enter and now you're  
**[2:17:27]** going to have those two components that  
**[2:17:29]** we need just select yes for this prompt  
**[2:17:33]** and that should be it we can now safely  
**[2:17:35]** go ahead and create the store switcher  
**[2:17:37]** let's just wait a couple of seconds  
**[2:17:39]** great so I'm going to rerun my project  
**[2:17:41]** again I'm going to collapse the terminal  
**[2:17:43]** and I'm going to refresh my page to  
**[2:17:45]** ensure that everything is up to date and  
**[2:17:48]** now I'm going to go into my components  
**[2:17:50]** folder right here here and I'm going to  
**[2:17:51]** create a new file called store-  
**[2:17:55]** switcher dtsx like that and the way I'm  
**[2:18:00]** going to write this well for now what we  
**[2:18:03]** can do is just export default function  
**[2:18:06]** store switcher like  
**[2:18:09]** that and just go ahead and return a div  
**[2:18:13]** which says store switcher like this so a  
**[2:18:16]** very simple uh function like that and  
**[2:18:19]** now that I have the I'm going to go back  
**[2:18:21]** into my Navar and I'm going to remove  
**[2:18:24]** this div which encapsulates the text  
**[2:18:26]** this will be a store switcher and I'm  
**[2:18:28]** going to add that new store switcher  
**[2:18:31]** component like this and it's going to be  
**[2:18:33]** a self-closing tag great and I'm going  
**[2:18:35]** to replace the import from dot to slash  
**[2:18:39]** components store switcher like this  
**[2:18:42]** great and now we have the text store  
**[2:18:43]** switcher in our navigation bar so let's  
**[2:18:47]** go ahead and let's continue developing  
**[2:18:49]** this so let's write um some props for  
**[2:18:52]** this store switcher I'm going to go  
**[2:18:54]** ahead and write  
**[2:18:56]** interface store switcher  
**[2:18:59]** props and that is actually going to  
**[2:19:02]** extend some popover trigger props and  
**[2:19:05]** our popover trigger props are going to  
**[2:19:07]** come from the shat CI popover component  
**[2:19:09]** that we just added so go ahead and write  
**[2:19:12]** extends popover trigger props do not  
**[2:19:16]** import it yet we're going to write our  
**[2:19:19]** own so before we continue working with  
**[2:19:21]** this you can just add an empty object  
**[2:19:23]** right here and you can see that I have  
**[2:19:25]** an error because we cannot find popover  
**[2:19:27]** trigger props so let's write that type  
**[2:19:29]** so type popover trigger props like that  
**[2:19:33]** is equal to react. component props  
**[2:19:37]** without ref and inside I'm going to open  
**[2:19:40]** some pointy brackets like this and I am  
**[2:19:43]** going to write type of popover trigger  
**[2:19:47]** and you can import popover trigger not  
**[2:19:49]** from radic but from do slui popover and  
**[2:19:52]** as always I'm going to replace this with  
**[2:19:54]** uh SL components slui popover great so  
**[2:19:58]** now we have the popover trigger props  
**[2:20:00]** which is a react. component props  
**[2:20:02]** without ra and in the pointy brackets  
**[2:20:05]** we're using a type of Pop power trigger  
**[2:20:07]** and now we can go back into this empty  
**[2:20:09]** object and add the actual items which we  
**[2:20:11]** want to be rendered in inside of this  
**[2:20:14]** store switcher and that is going to be  
**[2:20:16]** an array of objects and those objects  
**[2:20:18]** are going to be our stores so items  
**[2:20:21]** is going to be a type of store which you  
**[2:20:23]** can import from at Prisma client like  
**[2:20:26]** this so I'm just going to move that to  
**[2:20:28]** the top and separated and it's going to  
**[2:20:30]** be an array of those stores like that  
**[2:20:33]** perfect and now that we have that we can  
**[2:20:36]** go ahead and go into the uh parenthesis  
**[2:20:40]** of this store switcher function and we  
**[2:20:42]** can extract class name and items like  
**[2:20:45]** that and I want to give a default value  
**[2:20:48]** to these items of an empty array so we  
**[2:20:50]** can safely iterate over them even if  
**[2:20:52]** they are not loaded and just go ahead  
**[2:20:54]** and give a type to this object to be  
**[2:20:56]** store switcher props like this great so  
**[2:21:01]** now that we have that let's go ahead and  
**[2:21:03]** let's actually mark this component as  
**[2:21:05]** use client because it is going to use  
**[2:21:08]** the popover and the command which are  
**[2:21:10]** client components and we are also going  
**[2:21:12]** to ourselves use some inactivity here so  
**[2:21:16]** let's go ahead and let's first Define uh  
**[2:21:19]** all of the it and find items and  
**[2:21:22]** constants we need so we can safely add  
**[2:21:24]** them to our elements right here on the  
**[2:21:26]** bottom so first let's go ahead and add  
**[2:21:29]** this store model so con store model is  
**[2:21:32]** equal use store model and you can import  
**[2:21:35]** that from as/ hooks use store model like  
**[2:21:38]** that then let's add the params use  
**[2:21:42]** params and you can import that from next  
**[2:21:44]** SL navigation I'm going to move that to  
**[2:21:46]** the top below that let's add router so  
**[2:21:49]** router is also so from uh next SL  
**[2:21:52]** navigation so not from next SL router  
**[2:21:54]** but next SL navigation the same place we  
**[2:21:57]** imported our uh use params and go ahead  
**[2:22:00]** and just execute that like that and now  
**[2:22:04]** let's go ahead and format our items so  
**[2:22:07]** con formatted items because we are going  
**[2:22:10]** to iterate over them it's going to be  
**[2:22:12]** items. map it's going to accept a single  
**[2:22:15]** item and go ahead and return an  
**[2:22:17]** immediate object so we just need the  
**[2:22:19]** label which is going to be it item. name  
**[2:22:21]** and we need a value which is going to be  
**[2:22:23]** item. ID like that so now we using this  
**[2:22:27]** store object which has the ID and name  
**[2:22:29]** and well you if you remember in Prisma  
**[2:22:32]** created ad updated that and user ID as  
**[2:22:34]** well but we only need these two values  
**[2:22:37]** to create an array which is going to be  
**[2:22:39]** used in those popover and command  
**[2:22:42]** components which we just added great and  
**[2:22:44]** now let's go ahead and let's find which  
**[2:22:47]** of this store is the currently active  
**[2:22:49]** store so what is the ID in this  
**[2:22:52]** dashboard we have to Define from all the  
**[2:22:54]** stores that the user has which one do we  
**[2:22:57]** show as selected in this store switcher  
**[2:22:59]** so for that we're going to use a  
**[2:23:01]** constant called current store const  
**[2:23:03]** current store is equal to formatted  
**[2:23:06]** items. find item and we're going to use  
**[2:23:10]** item. value and we're going to check if  
**[2:23:13]** it is identical to param that store ID  
**[2:23:16]** so let's go ahead and look over this so  
**[2:23:19]** we're ating over formatted items we are  
**[2:23:22]** picking the specific item and we are  
**[2:23:24]** comparing this value which we know is  
**[2:23:27]** the ID of the store and we are comparing  
**[2:23:29]** it to the currently active ID in our URL  
**[2:23:33]** which is uh of course the actual store  
**[2:23:36]** ID so that's how we know okay so  
**[2:23:39]** whichever item in this array has the  
**[2:23:41]** same ID as what is currently in the URL  
**[2:23:44]** is the currently selected store great  
**[2:23:49]** and now that we have that left let's add  
**[2:23:51]** one last function which is going to  
**[2:23:52]** trigger uh what happens once we click on  
**[2:23:55]** a different store so const on store  
**[2:23:58]** select it's going to accept uh store  
**[2:24:02]** which is a type of store like this uh  
**[2:24:05]** actually it's type of formatted items so  
**[2:24:08]** well we can just easily do this open an  
**[2:24:10]** object and write value which is a type  
**[2:24:12]** of string and label which is a type of  
**[2:24:14]** string like that uh go ahead and open  
**[2:24:17]** this Arrow function and just write set  
**[2:24:19]** open to be  
**[2:24:21]** false uh oh yes we also need uh the  
**[2:24:24]** state for the open my apologies so this  
**[2:24:27]** is going to control uh the actual  
**[2:24:30]** popover so go ahead and write const open  
**[2:24:32]** set open use state which you can import  
**[2:24:36]** from react and default value is going to  
**[2:24:38]** be false like this great and now we can  
**[2:24:42]** replace this set open like this and  
**[2:24:46]** router. push is going to be backtick  
**[2:24:49]** slash  
**[2:24:51]** store that value so once we click on a  
**[2:24:54]** new store we're going to close the store  
**[2:24:56]** switcher and we are going to redirect to  
**[2:24:59]** slash store ID but the new one which we  
**[2:25:02]** selected from the nav uh from the store  
**[2:25:05]** switcher great and now that we have uh  
**[2:25:07]** all of these things here we can go ahead  
**[2:25:10]** uh and start creating our popover so  
**[2:25:13]** instead of a div it's not going to be a  
**[2:25:15]** div so you can remove that go ahead and  
**[2:25:17]** write  
**[2:25:18]** popover and you can import that from add  
**[2:25:20]** components slui popovers like this so  
**[2:25:24]** just make sure uh I'm going to move  
**[2:25:26]** react to the top just make sure that you  
**[2:25:27]** imported popover and popover trigger  
**[2:25:30]** from s/ components UI popover not  
**[2:25:32]** accidentally from uh radics great let's  
**[2:25:36]** give some values here so open is going  
**[2:25:38]** to be open on open change is going to be  
**[2:25:41]** set open great now inside we're going to  
**[2:25:45]** add the popover trigger which we already  
**[2:25:48]** have imported uh like this and let's  
**[2:25:51]** give it a prop as child like that inside  
**[2:25:56]** of this pop over trigger we're going to  
**[2:25:57]** use our button component which you can  
**[2:26:00]** import from /ui button right here but of  
**[2:26:04]** course I'm going to modify that to go to  
**[2:26:06]** SL components because I just think it's  
**[2:26:09]** much cleaner that way great now inside  
**[2:26:12]** of this button component what we are  
**[2:26:14]** going to do uh is we're going to add an  
**[2:26:17]** icon and a label so the icon we are  
**[2:26:19]** going to use is going to be store so go  
**[2:26:23]** ahead and write a store like this and  
**[2:26:24]** you can see I have an uh import from  
**[2:26:26]** Lucid Das react  
**[2:26:29]** so uh obviously what I have to do you  
**[2:26:32]** can see that I have a mismatch right  
**[2:26:34]** here so let's try and uh rename this so  
**[2:26:36]** I'm using the store import from Prisma  
**[2:26:38]** client and the icon is also named store  
**[2:26:40]** so let's try and rename this so in this  
**[2:26:43]** import from Lucid react let's add store  
**[2:26:46]** as Store icon and now you can see that  
**[2:26:49]** the conflict has gone away and I'm just  
**[2:26:50]** going to move this along the top with  
**[2:26:52]** the rest of the Imports uh if you're  
**[2:26:54]** wondering where do we get this Lucid  
**[2:26:56]** react that has been added using Shad  
**[2:26:58]** cnii if you're getting any errors here  
**[2:27:01]** uh you can go ahead and manually install  
**[2:27:03]** that but I'm pretty confident you should  
**[2:27:04]** have it you can check in your  
**[2:27:06]** package.json let's see Lucid D react and  
**[2:27:10]** there we go uh it is right here and it  
**[2:27:12]** was added when I installed my shaten in  
**[2:27:15]** it great so now we have the store icon  
**[2:27:18]** so instead of writing store here I'm  
**[2:27:19]** going to write Store icon uh like this  
**[2:27:22]** and you can see how I have a big button  
**[2:27:24]** here with the store now so let's go  
**[2:27:26]** ahead and let's actually give it some uh  
**[2:27:29]** class name so class name is going to be  
**[2:27:33]** uh mr-2 so margin margin WR 2 h-4 and  
**[2:27:39]** W-4 like that and let's go ahead and  
**[2:27:43]** let's give some values to this button  
**[2:27:45]** component so variant is going to be  
**[2:27:48]** outline size is going to be small like  
**[2:27:52]** this roll is going to be combo  
**[2:27:57]** box uh and our area-  
**[2:28:01]** expanded  
**[2:28:03]** whoops area- expanded so this is some  
**[2:28:06]** access these are some accessibility  
**[2:28:07]** features we are going to map that uh to  
**[2:28:10]** the open value like this area- label is  
**[2:28:14]** going to be select a store which is also  
**[2:28:16]** an accessibility feature and the class  
**[2:28:19]** name uh we're going to use CN feature  
**[2:28:22]** again so you can import CN from at/ Libs  
**[2:28:24]** U right here go ahead and open  
**[2:28:28]** parenthesis and first let's give it some  
**[2:28:30]** default values so  
**[2:28:31]** w-200 pixels like this justify Dash  
**[2:28:35]** between and then add a comma class name  
**[2:28:39]** like this great so you can see now that  
**[2:28:42]** I have my uh store right here perfect  
**[2:28:46]** and inside what I'm going to write uh  
**[2:28:49]** for now we can just write something like  
**[2:28:52]** uh I don't know current store like this  
**[2:28:55]** but let's actually move this below the  
**[2:28:58]** store icon like  
**[2:29:00]** that and now just after this current  
**[2:29:04]** store text let's add another icon called  
**[2:29:08]** Chevrons uh Chevrons up down so let's go  
**[2:29:12]** ahead and write that Chevrons up down  
**[2:29:15]** like this and that is also imported from  
**[2:29:19]** Lucid rea so the same place where we  
**[2:29:21]** added the store and remed it as Store  
**[2:29:23]** icon but we don't need to do that for  
**[2:29:25]** Chevron because we don't have the same  
**[2:29:27]** name anywhere so we can use Chevron up  
**[2:29:29]** down right here and let's go ahead and  
**[2:29:32]** let's give this some class name as well  
**[2:29:35]** so class name is going to be ml- aouto  
**[2:29:39]** h-4 W-4  
**[2:29:43]** shrink d0 and opacity D50 so we get the  
**[2:29:47]** desired uh look right here great now  
**[2:29:49]** this button is starting to look like  
**[2:29:51]** something great and that finishes our  
**[2:29:54]** popover trigger so now we can go outside  
**[2:29:57]** of that and create the popover content  
**[2:30:00]** so go ahead and write popover content  
**[2:30:03]** and make sure you import it from at/  
**[2:30:05]** components UI pop over right here the  
**[2:30:08]** same way we did with popover trigger and  
**[2:30:10]** the actual popover uh like  
**[2:30:13]** that great now uh what I want to do is  
**[2:30:16]** addit a class name so give a class name  
**[2:30:18]** w square brackets 200 pixels and padding  
**[2:30:23]** zero like that great uh and inside I'm  
**[2:30:27]** going to add a command component which  
**[2:30:29]** you can import from /ui command like  
**[2:30:33]** this and I'm going to immediately  
**[2:30:35]** reimport this at slash components just  
**[2:30:38]** to stay consistent great now that I have  
**[2:30:41]** this command  
**[2:30:42]** component inside of it I'm going to add  
**[2:30:45]** another component command list which is  
**[2:30:48]** also available from at SL component slui  
**[2:30:51]** SL uh command so just make sure you have  
**[2:30:54]** both of those  
**[2:30:56]** Imports and then I'm going to add a  
**[2:30:58]** command input also available from add/  
**[2:31:02]** components UI component like that let's  
**[2:31:05]** give it a placeholder of search store  
**[2:31:09]** and it's going to be a self uh closing  
**[2:31:11]** tag so  
**[2:31:13]** placeholder like this great you can see  
**[2:31:16]** uh how it says search store right here  
**[2:31:19]** and you can see when I I click it opens  
**[2:31:21]** and when I close outside it closes  
**[2:31:23]** perfect this is exactly uh what we  
**[2:31:25]** wanted to do uh great now that we have  
**[2:31:28]** that let's go and add command  
**[2:31:31]** empty uh and make sure you import  
**[2:31:33]** command empty uh from uh s/ components  
**[2:31:37]** UI command as well like this and the  
**[2:31:41]** command empty is going to say no store  
**[2:31:44]** found like  
**[2:31:47]** this okay so we cannot see that yet  
**[2:31:50]** uh yeah because we're missing some other  
**[2:31:52]** content but you're going to see how that  
**[2:31:54]** looks in a moment great so below that  
**[2:31:56]** add command Group which you can import  
**[2:31:58]** from at/ components UI command as well  
**[2:32:01]** and this command group is going to have  
**[2:32:03]** a heading  
**[2:32:05]** of  
**[2:32:07]** stores like that and inside we are going  
**[2:32:11]** to iterate over formatted items which is  
**[2:32:14]** a constant we created just a couple of  
**[2:32:16]** minutes ago and we're going to write map  
**[2:32:20]** we're going to get the individual  
**[2:32:22]** store like this and we're going to  
**[2:32:25]** return another command item which we  
**[2:32:28]** have from at/ components UI  
**[2:32:31]** command and inside let's go ahead let's  
**[2:32:34]** give some props here first so we're  
**[2:32:36]** going to write uh okay we have an error  
**[2:32:38]** cannot find uh formatted items so let's  
**[2:32:41]** see what I did wrong here oh looks like  
**[2:32:44]** I made a mistake my apologies uh you  
**[2:32:47]** don't have to remove everything I think  
**[2:32:49]** I just uh remove my formatted items  
**[2:32:51]** somehow yeah I think I selected it and  
**[2:32:53]** then removed it so I'm just going to  
**[2:32:54]** write it again so formatted Items Map  
**[2:33:00]** store like this return the  
**[2:33:03]** command item from at/ components UI  
**[2:33:07]** command so make sure you have the  
**[2:33:10]** command the command input command list  
**[2:33:12]** command empty command group and command  
**[2:33:16]** item uh from s/ components UI command  
**[2:33:19]** all right let's go ahead and give this a  
**[2:33:22]** key of store that value let's give it an  
**[2:33:25]** on select to Be an Arrow function which  
**[2:33:29]** is going to trigger on store select and  
**[2:33:31]** pass in the store and let's give it a  
**[2:33:34]** class name to have a small text inside  
**[2:33:38]** like that and let's add the store icon  
**[2:33:41]** in here again let's give it a class name  
**[2:33:44]** of uh margin right 2 h-4 and  
**[2:33:48]** W-4 like like that and inside we're  
**[2:33:51]** going to render store. label and after  
**[2:33:54]** that label we're going to add a check  
**[2:33:56]** icon also from Lucid react so make sure  
**[2:33:58]** you import the check from Lucid react uh  
**[2:34:01]** and it's going to be dynamically styled  
**[2:34:04]** so it's a self-closing tag and let's  
**[2:34:06]** give it a class name which is going to  
**[2:34:08]** be CN of course because it's going to be  
**[2:34:11]** dynamically styled so the first  
**[2:34:13]** parameter is going to be the default  
**[2:34:14]** Styles which is margin left Auto so it's  
**[2:34:17]** all the way to the right h- 4 and W-4  
**[2:34:21]** and then in the second one we're going  
**[2:34:22]** to check if the current store question  
**[2:34:24]** mark. value is identical to store that  
**[2:34:29]** value if that is the case in that case  
**[2:34:32]** I'm going to add opacity -100 otherwise  
**[2:34:36]** opacity  
**[2:34:37]** d0 like this uh perfect so now that we  
**[2:34:41]** have that let's see if something more is  
**[2:34:44]** visible there we go uh so you can see  
**[2:34:46]** that now I have my stores heading right  
**[2:34:49]** here but Curr L we don't have any items  
**[2:34:51]** to iterate over but that's completely  
**[2:34:53]** fine uh we can continue uh to develop  
**[2:34:56]** this so outside of this command list  
**[2:34:58]** component but still inside of the  
**[2:35:00]** command uh let's go ahead and add  
**[2:35:03]** command separator which is also imported  
**[2:35:06]** from at/ components UI command and  
**[2:35:09]** actually it is a self-closing tag so I  
**[2:35:12]** imported it right here great and inside  
**[2:35:15]** of that let's add command uh list again  
**[2:35:18]** so a new command list  
**[2:35:20]** command group again and command  
**[2:35:25]** item again and this one is going to have  
**[2:35:29]** on select to Be an Arrow function it's  
**[2:35:34]** going to close the current command and  
**[2:35:37]** it's going to trigger store model on  
**[2:35:39]** open so this is if you might guess going  
**[2:35:42]** to be a button which we're going to use  
**[2:35:44]** to create new stores so let's add an  
**[2:35:47]** icon plus circle from Lucid react as  
**[2:35:50]** well so I added it right here it's a  
**[2:35:53]** self closing tag let's give it a class  
**[2:35:55]** name of mr-2 h-5 and  
**[2:35:59]** w-5 like this and create  
**[2:36:04]** store as the text right here so now you  
**[2:36:07]** can see that at the bottom I have a  
**[2:36:08]** create store which when I click triggers  
**[2:36:11]** this model to create new store perfect  
**[2:36:13]** that's exactly uh what we wanted and we  
**[2:36:16]** can use this create store uh to actually  
**[2:36:19]** create new stores because it's working  
**[2:36:21]** so that's the power of that sued uh  
**[2:36:24]** store management that we created uh in  
**[2:36:26]** the previous tutorials we can trigger  
**[2:36:28]** the model from anywhere and the  
**[2:36:30]** functionality is going to work great so  
**[2:36:33]** now what's actually missing is that  
**[2:36:35]** instead of rendering Uh current store  
**[2:36:38]** right here uh we actually render the  
**[2:36:41]** name of the current store and for that  
**[2:36:43]** we can use this current store constant  
**[2:36:45]** right here uh but what's going to happen  
**[2:36:48]** right now current store question mark  
**[2:36:50]** that label is going to yield empty  
**[2:36:53]** because we have not passed any stores to  
**[2:36:55]** this store switcher you can actually see  
**[2:36:57]** that it accepts the items but in our  
**[2:36:59]** Novar component we have not passed any  
**[2:37:02]** items here so let's go ahead and use  
**[2:37:04]** this Novar component to actually fetch  
**[2:37:07]** all of our stores available uh which  
**[2:37:10]** this user owns So  
**[2:37:13]** const user ID first from out we can  
**[2:37:16]** import that from clerk like that if if  
**[2:37:19]** by chance there is no user ID in that  
**[2:37:22]** case we're going to use the redirect  
**[2:37:24]** from next navigation to go to slash sign  
**[2:37:26]** Dash in like that otherwise let's go  
**[2:37:29]** ahead and get our stores so our stores  
**[2:37:32]** are going to need Prisma and we're going  
**[2:37:34]** to need to await that function so let's  
**[2:37:36]** mark our Navar function as a synchronous  
**[2:37:39]** first and then we can write await Prisma  
**[2:37:42]** DB which you can import from s/s Prisma  
**[2:37:45]** DB I'm just going to move this next  
**[2:37:47]** navigation to the top Prisma DB  
**[2:37:50]** store. find many because we want to find  
**[2:37:52]** all the stores where user ID is equal to  
**[2:37:57]** this user ID again this is a short hand  
**[2:37:59]** for this if you want you can write it  
**[2:38:01]** like that great so now that we have the  
**[2:38:03]** stores we can go ahead and pass that in  
**[2:38:06]** as items stores right here and there we  
**[2:38:10]** go you can see that the current store I  
**[2:38:11]** have uh right here is the test store so  
**[2:38:16]** I can actually even search for it but if  
**[2:38:17]** I search for something else you can see  
**[2:38:19]** I get that empty message but if I click  
**[2:38:21]** create store and let's add let's name it  
**[2:38:23]** new store for example and click continue  
**[2:38:26]** if everything is done correctly there we  
**[2:38:28]** go the active store is new store and you  
**[2:38:31]** can see how I have the store right here  
**[2:38:33]** in the dashboard and I can go back to  
**[2:38:35]** this one and there we go my dashboard is  
**[2:38:37]** saying active store is test store three  
**[2:38:39]** new store active store is new store and  
**[2:38:42]** you can see how dynamically my URL  
**[2:38:45]** changes great you completed a very  
**[2:38:47]** important component and now we we are  
**[2:38:49]** ready to go to the settings and show you  
**[2:38:52]** how we can rename our store or delete  
**[2:38:56]** it now let's go ahead and let's create  
**[2:38:59]** our settings form so in order to do that  
**[2:39:02]** I'm going to collapse everything in my  
**[2:39:04]** navigation bar here and I'm going to go  
**[2:39:06]** into the dashboard folder inside store  
**[2:39:08]** ID inside routes where our page. DSX is  
**[2:39:12]** and I'm going to create a new folder  
**[2:39:14]** called settings like this and inside of  
**[2:39:17]** this settings I'm going to create a new  
**[2:39:19]** file page. DSX like this and I'm going  
**[2:39:23]** to use a shortcut settings page like  
**[2:39:26]** this and I'm going to create a div which  
**[2:39:28]** is just going to render hello settings  
**[2:39:32]** like that and save that file and now  
**[2:39:35]** when you click on this settings right  
**[2:39:36]** here you're going to get redirected to  
**[2:39:38]** that exact uh page and that exact text  
**[2:39:42]** right here uh great so what I want to do  
**[2:39:45]** next is I want to check in this page if  
**[2:39:48]** I am authenticated  
**[2:39:49]** and if I can get the store in the URL  
**[2:39:52]** because you can see my URL is the store  
**[2:39:55]** id/ settings because that is a structure  
**[2:39:58]** that we created here so we use the store  
**[2:40:00]** id/ settings this parenthesis again mean  
**[2:40:03]** nothing it's just an organizational  
**[2:40:06]** folder which does reflect individual  
**[2:40:08]** layout but it has no effect on the URL  
**[2:40:11]** so regardless of this same dashboard our  
**[2:40:14]** route is SL Store id/ settings great  
**[2:40:19]** now inside let's go ahead and do that so  
**[2:40:22]** first I want to extract the params  
**[2:40:24]** because we're using server components we  
**[2:40:26]** are using next 13 that means that we  
**[2:40:29]** always have the params in our server  
**[2:40:31]** components so let's go ahead and write  
**[2:40:33]** uh an interface settings page props like  
**[2:40:37]** that and params inside are going to have  
**[2:40:39]** store ID which is a type of string like  
**[2:40:42]** that and then you can assign those props  
**[2:40:44]** right here so react. FC settings page  
**[2:40:48]** props  
**[2:40:50]** and you can get the parms right here  
**[2:40:52]** perfect now let's start with our user ID  
**[2:40:55]** so const user ID is equal to out from  
**[2:41:00]** clerk nextjs right here at the top let's  
**[2:41:03]** check if by chance there is no user ID  
**[2:41:06]** in that case we are going to redirect  
**[2:41:08]** from next navigation to slash sign in  
**[2:41:13]** like this great and now let's find the  
**[2:41:16]** store from the parameters so cons store  
**[2:41:19]** is equal to await prism db. store. find  
**[2:41:24]** first like this and I made a couple of  
**[2:41:28]** mistakes in this line so first things  
**[2:41:29]** first for the await to work we need to  
**[2:41:32]** Mark our uh function as asynchronous at  
**[2:41:35]** the top next I have to import Prisma DB  
**[2:41:38]** so let's go ahead and do that import  
**[2:41:40]** Prisma DB from at/ lib Prisma DB and  
**[2:41:43]** lastly I made a typo so find first like  
**[2:41:47]** this and then where inside I'm going to  
**[2:41:50]** search for an ID which is parents at  
**[2:41:52]** store ID and user ID which is equal to  
**[2:41:55]** this user ID right here great so now we  
**[2:41:59]** have that and if there is no  
**[2:42:02]** store in that case we're going to  
**[2:42:04]** redirect to slash like this so what why  
**[2:42:08]** do we do this how is this even possible  
**[2:42:11]** of happening well don't forget uh while  
**[2:42:14]** we are using our navigation bar we are  
**[2:42:16]** going to get the correct URL but if we  
**[2:42:19]** are not using the correct uh navigation  
**[2:42:21]** but let's say I manually type in 1 two 3  
**[2:42:23]** like this you can see what happens we're  
**[2:42:26]** going to load the page and I'm back on  
**[2:42:28]** my dashboard so when I click the nov bar  
**[2:42:31]** yeah almost always we going to get the  
**[2:42:33]** correct ID but always remember user can  
**[2:42:35]** write whatever they want so that's why  
**[2:42:38]** we have to protect against those kind of  
**[2:42:40]** stuff uh great and now that we have that  
**[2:42:42]** let's go ahead and let's add uh some  
**[2:42:44]** styles to this div right here so go  
**[2:42:48]** ahead uh and write class name let's give  
**[2:42:51]** it a flex Das call go ahead and open uh  
**[2:42:55]** another div surrounding uh this text and  
**[2:42:59]** let's give it the class name of flex D1  
**[2:43:02]** space- y-4 padding eight and padding top  
**[2:43:07]** six like this now you can see that it's  
**[2:43:09]** a little bit centered like that and now  
**[2:43:12]** I'm going to create a new component here  
**[2:43:14]** called settings form like this so where  
**[2:43:19]** are we going to create that well  
**[2:43:21]** anywhere you want the components have no  
**[2:43:23]** rules to say in next 13 but to stay  
**[2:43:26]** consistent this settings form component  
**[2:43:29]** is only going to be used inside of this  
**[2:43:31]** settings route meaning that we can  
**[2:43:33]** safely create it in here so I'm going to  
**[2:43:35]** create a new components folder inside of  
**[2:43:37]** this settings folder uh in the same lay  
**[2:43:41]** uh uh in the same level of the page. TSX  
**[2:43:44]** and inside I'm going to create a new  
**[2:43:45]** file settings- form. TSX right like this  
**[2:43:50]** perfect so let's go ahead and write  
**[2:43:53]** export con settings form like this it's  
**[2:43:56]** going to be an arrow function and I'm  
**[2:43:58]** just going to return a div which says  
**[2:44:01]** settings form like this and now I can go  
**[2:44:05]** back in my page. DSX and I can go ahead  
**[2:44:08]** and import that so import settings form  
**[2:44:12]** uh from do/ components settings form so  
**[2:44:15]** this is the only time I will allow using  
**[2:44:18]** the uh add sign I mean allow I'm not  
**[2:44:20]** forbidding you to do it I'm talking  
**[2:44:22]** about myself you know I like to add the  
**[2:44:24]** uh add sign and be consistent but this  
**[2:44:27]** is not the same thing so I'm per I need  
**[2:44:29]** a DOT here because I'm accessing this  
**[2:44:32]** level of components I'm not accessing  
**[2:44:34]** this component so this it's a completely  
**[2:44:37]** different folder that I'm accessing  
**[2:44:38]** that's why it's fine to use it this way  
**[2:44:40]** and no need to use an alas because it's  
**[2:44:43]** a very specific case great and now that  
**[2:44:46]** we have this settings form uh what I  
**[2:44:48]** want want to do is I want to give it uh  
**[2:44:51]** this store because this store uh along  
**[2:44:55]** uh for serving for us to check whether  
**[2:44:58]** it actually exists to confirm that the  
**[2:45:00]** URL ID is correct it's also going to  
**[2:45:02]** serve as the initial data for our  
**[2:45:05]** settings form so we load the store here  
**[2:45:08]** and then we're going to pass it in this  
**[2:45:10]** settings form which is going to be a  
**[2:45:11]** client component and that way we're  
**[2:45:13]** going to prefill the input for the name  
**[2:45:16]** of our store or any other settings if  
**[2:45:18]** you might expand your store in the  
**[2:45:20]** future so let's go ahead and add uh the  
**[2:45:23]** properties for that so I'm going to go  
**[2:45:25]** ahead and first I'm going to mark this  
**[2:45:26]** as use client and now I'm going to write  
**[2:45:30]** uh the interface settings form props  
**[2:45:33]** like that and I'm going to write initial  
**[2:45:35]** data to be a type of store which you can  
**[2:45:38]** import from at Prisma SL client like  
**[2:45:42]** this and then you can go ahead and  
**[2:45:44]** assign this to react FC settings form  
**[2:45:47]** props and I'm going to extract the  
**[2:45:49]** initial data like this perfect and now  
**[2:45:52]** if I go back in my page. TSX you can see  
**[2:45:55]** that it's expecting that so initial data  
**[2:45:58]** is equal to the store that we just  
**[2:46:00]** fetched and also if we didn't do this  
**[2:46:02]** we'd also get an error because store is  
**[2:46:04]** potentially undefine so this is a both  
**[2:46:06]** types typescript protection and well  
**[2:46:09]** user experience protection and now we  
**[2:46:11]** can continue developing uh in this  
**[2:46:14]** settings form right here so let's go  
**[2:46:17]** ahead and add some class name here class  
**[2:46:19]** name is going to be Flex items D Center  
**[2:46:22]** and justify Das between like that uh and  
**[2:46:26]** now instead of having this settings form  
**[2:46:28]** right here I'm going to use a heading  
**[2:46:30]** component which we do not have yet uh  
**[2:46:33]** and this heading component is going to  
**[2:46:35]** accept two props it's going to have a  
**[2:46:36]** title of settings and it's going to have  
**[2:46:38]** a description of manage store  
**[2:46:42]** preferences like this or I mean whatever  
**[2:46:44]** you want it's just a label and if I save  
**[2:46:47]** of course um we are going to get an  
**[2:46:48]** error uh because the header component uh  
**[2:46:51]** does not exist yet so let's go ahead and  
**[2:46:53]** let's create that I'm going to create it  
**[2:46:56]** in the same place where our buttons are  
**[2:46:58]** because this is going to be reusable  
**[2:46:59]** throughout the project so inside  
**[2:47:01]** components folder inside UI I'm going to  
**[2:47:03]** create a new file called heading. DSX  
**[2:47:06]** like this I'm going to write an  
**[2:47:07]** interface heading  
**[2:47:09]** props title is going to be string and  
**[2:47:12]** description is going to be string like  
**[2:47:14]** that and then I'm going to export const  
**[2:47:17]** heading which is a type of react FC and  
**[2:47:20]** accepts The Heading props like that and  
**[2:47:22]** then I can destructure those so title  
**[2:47:25]** and description like that and let's go  
**[2:47:28]** ahead and just return this Arrow  
**[2:47:29]** function and I'm going to return a very  
**[2:47:31]** simple structure so the div is going to  
**[2:47:34]** encapsulate an H2 element which is going  
**[2:47:36]** to render our title and below that we're  
**[2:47:38]** going to have a paragraph which is going  
**[2:47:40]** to render our  
**[2:47:42]** description so let's go back and add  
**[2:47:45]** that in our settings form so I'm going  
**[2:47:47]** to go uh right here and I'm going to  
**[2:47:49]** write  
**[2:47:51]** import heading from at/ components UI  
**[2:47:56]** heading like this and you can see that  
**[2:47:59]** now I have the settings title and the  
**[2:48:01]** manage store preferences right here so  
**[2:48:03]** let's style that a little bit so we can  
**[2:48:05]** see what we're doing so class name  
**[2:48:07]** inside of this heading component for the  
**[2:48:08]** H2 element is going to be text D3 Excel  
**[2:48:11]** which is going to enlarge the text then  
**[2:48:13]** I'm going to give it a bold styling and  
**[2:48:16]** after that I'm going to give it tracking  
**[2:48:17]** Dash TI which is just going to prove the  
**[2:48:20]** letter spacing a little bit if you're  
**[2:48:22]** wondering how do I have this Tailwind  
**[2:48:23]** auto complete and how do I see these  
**[2:48:25]** classes when I hover it's an extension  
**[2:48:28]** uh for  
**[2:48:28]** Tailwind so just type in Tailwind in  
**[2:48:31]** your extension and it's the first one  
**[2:48:32]** the Tailwind CSS intellisense great so  
**[2:48:35]** now that we have that uh that's good  
**[2:48:38]** let's go ahead and give the paragraph  
**[2:48:40]** also some Styles so I want to give it a  
**[2:48:43]** smaller text so small text like this and  
**[2:48:46]** text- muted D foreground like this great  
**[2:48:50]** I think this looks really good uh and  
**[2:48:52]** we're going to reuse this across the  
**[2:48:53]** project so now we can safely go back uh  
**[2:48:56]** in our settings form and what I want to  
**[2:48:59]** do is I Bel alongside alongside this  
**[2:49:01]** heading I want to say I want to give  
**[2:49:03]** another element which is going to be our  
**[2:49:04]** button to remove this store so go ahead  
**[2:49:07]** and add the button which you can import  
**[2:49:08]** from add/ components UI button uh like  
**[2:49:12]** this uh let's go ahead let's give it a  
**[2:49:15]** disabled actually it's not yeah we're  
**[2:49:18]** going to have disabled later when we add  
**[2:49:20]** some states but not for now so the  
**[2:49:22]** variant is going to be  
**[2:49:23]** destructive uh the size is going to be  
**[2:49:26]** small uh and on click for now can be  
**[2:49:30]** just an empty function like this and  
**[2:49:33]** it's going to hold an icon trash which  
**[2:49:36]** you can import from Lucid react like  
**[2:49:39]** this and let's go ahead and give this a  
**[2:49:41]** class name of  
**[2:49:44]** h-4 and  
**[2:49:46]** W-4 like this if you want you can  
**[2:49:49]** experiment with size icon maybe that  
**[2:49:51]** looks even better so small or icon  
**[2:49:54]** choose one of those uh great so now we  
**[2:49:57]** have that and you can see how that's  
**[2:49:58]** going to trigger I mean you can see but  
**[2:50:01]** that is going to trigger our alert uh  
**[2:50:03]** model uh great now that we have that uh  
**[2:50:06]** I want to add a separator uh after this  
**[2:50:10]** entire uh thing so uh the way I'm going  
**[2:50:13]** to do that is well first I'm going to  
**[2:50:15]** encapsulate all of this in a fragment  
**[2:50:18]** like this so all of this is going to be  
**[2:50:20]** in a fragment uh and in here I want to  
**[2:50:22]** add that separator what separator am I  
**[2:50:25]** talking about I'm talking about a  
**[2:50:26]** component from shaten UI so go into the  
**[2:50:29]** components find the separator uh in the  
**[2:50:32]** uh sidebar and here you have the  
**[2:50:34]** installation so npx shat cnii at latest  
**[2:50:37]** at separator so I'm going to copy this  
**[2:50:39]** from the npm uh I'm going to just expand  
**[2:50:42]** my uh code screen a little bit I'm going  
**[2:50:44]** to go in the terminal and there we go  
**[2:50:46]** this is the command so npx shat cn- UI  
**[2:50:49]** at latest at separator like that and  
**[2:50:52]** let's go ahead and just press yes for  
**[2:50:54]** this option and that is going to install  
**[2:50:57]** our separator and then you can mpm run  
**[2:50:59]** Dev again and I'm just going to refresh  
**[2:51:02]** my page because of course I shut down uh  
**[2:51:04]** the  
**[2:51:05]** application so just below this div which  
**[2:51:08]** encapsulates our heading and our button  
**[2:51:10]** I'm going to add that separator which is  
**[2:51:12]** now available both from radic and  
**[2:51:15]** component but of course we're using it  
**[2:51:16]** from at/ components UI separator because  
**[2:51:19]** that is the shetan UI version of it and  
**[2:51:21]** once I save you can see how and I have a  
**[2:51:23]** nice line uh right here separating  
**[2:51:26]** everything else great uh and now it's  
**[2:51:29]** time for us to actually build our form  
**[2:51:33]** so first thing I'm going to add is the  
**[2:51:35]** form schema so const form schema is  
**[2:51:38]** equal to Z and if you remember there's a  
**[2:51:41]** specific way we have to import Zod so  
**[2:51:43]** import uh asteris as Z from Zod like  
**[2:51:47]** this and then we can say Z  
**[2:51:50]** doob and inside the field name is going  
**[2:51:53]** to be z. string with a minimum of one  
**[2:51:56]** letter like that perfect now we have a  
**[2:51:59]** form schema now that we have the form  
**[2:52:01]** schema let's also just create a type for  
**[2:52:04]** the settings form values so type  
**[2:52:06]** settings form values are going to be z.  
**[2:52:10]** info open pointy brackets and write type  
**[2:52:13]** off form schema so that's just so we  
**[2:52:17]** don't have to write the this every  
**[2:52:19]** single time we can reuse this when we  
**[2:52:21]** need it uh great and now that we have  
**[2:52:23]** that we can go ahead and we can actually  
**[2:52:27]** uh create our form so I'm going to write  
**[2:52:29]** const form is equal use form from react  
**[2:52:32]** hook form and I'm going to immediately  
**[2:52:33]** move this library to the top of my  
**[2:52:35]** imports uh and in this use form first  
**[2:52:38]** I'm going to give it the settings form  
**[2:52:40]** values like that and inside I'm going to  
**[2:52:43]** open an object and I'm going to add the  
**[2:52:46]** resolver which we can get from Zod uh  
**[2:52:49]** resolver from at hook form resolvers Zod  
**[2:52:52]** so I'm going to move that to to top as  
**[2:52:54]** well because it is also a global UT this  
**[2:52:57]** ad sign don't be confused but this ad  
**[2:52:59]** sign same thing with Prisma so this at  
**[2:53:01]** sign has no correlation with our alas at  
**[2:53:04]** sign this is how the package was named  
**[2:53:07]** it has nothing to do with our AD Sign  
**[2:53:09]** you can see that our AD Sign always  
**[2:53:11]** requires a slash but this one doesn't  
**[2:53:14]** just if you're by chance confused by  
**[2:53:16]** this great so we have this Zod resolve  
**[2:53:18]** from ad hook for/ resolvers Zod and  
**[2:53:22]** inside I'm just going to pass the form  
**[2:53:24]** schema like this and I'm going to give  
**[2:53:27]** it a default values of initial data  
**[2:53:31]** which is the prop that we have and we  
**[2:53:33]** are passing uh the store as initial data  
**[2:53:37]** perfect so now we have that working and  
**[2:53:40]** now let's go ahead uh and let's actually  
**[2:53:43]** create some states here so we're going  
**[2:53:46]** to need the uh open  
**[2:53:49]** and set open from use state which is  
**[2:53:53]** imported from react right here and give  
**[2:53:55]** it a default value of false let's also  
**[2:53:57]** do the same for loading and set loading  
**[2:54:00]** which is also use State false and let's  
**[2:54:03]** just move this uh to the top so the open  
**[2:54:07]** and set open is actually going to  
**[2:54:09]** control our Alert model and if you're  
**[2:54:11]** wondering why did I not create the Alert  
**[2:54:13]** model in the two store that is because  
**[2:54:16]** our Alert model is going to call  
**[2:54:18]** different API routes every single time  
**[2:54:20]** so unfortunately I cannot reuse it the  
**[2:54:22]** same way I did with the create store  
**[2:54:25]** model for example which wherever it's  
**[2:54:27]** opened does the exact same API call to  
**[2:54:30]** create a new store but our delete Model  
**[2:54:33]** is going to confirm uh deletion of  
**[2:54:36]** different entities such as this settings  
**[2:54:38]** is going to delete the store in our  
**[2:54:40]** products is going to delete the product  
**[2:54:42]** categories Etc so that's why we're going  
**[2:54:45]** to have to uh use it in a different way  
**[2:54:47]** great now let's go ahead uh and well I  
**[2:54:51]** think we can go ahead and actually start  
**[2:54:53]** creating our form but we do that before  
**[2:54:55]** we do that I'm just going to add an on  
**[2:54:56]** submit function here it's going to be as  
**[2:54:59]** synchronous the data is going to be  
**[2:55:01]** settings form values like that and for  
**[2:55:05]** now you can just  
**[2:55:07]** console log those values the same thing  
**[2:55:10]** we did uh before so data or values  
**[2:55:13]** however you want to call this prop it's  
**[2:55:14]** not  
**[2:55:15]** important great so now let's actually go  
**[2:55:18]** ahead and let's start creating this form  
**[2:55:20]** so just below this separator right here  
**[2:55:23]** what I'm going to do is I'm going to add  
**[2:55:25]** the form and you can import that from  
**[2:55:27]** at/ components UI form so the same thing  
**[2:55:30]** we did in our store model uh and inside  
**[2:55:33]** of this form before we continue I'm just  
**[2:55:36]** going to go ahead and spread the form  
**[2:55:39]** which we have from this use form hook  
**[2:55:41]** right here and inside I'm going to open  
**[2:55:44]** the native HTML form element and I'm  
**[2:55:47]** going to give it an on sub MIT to be  
**[2:55:49]** form. handle submit and it's going to uh  
**[2:55:54]** get onsubmit which is our custom on  
**[2:55:56]** submit right here at the top inside  
**[2:55:59]** great and let's also give it a class  
**[2:56:01]** name I'm just going to expand so you can  
**[2:56:03]** see what I'm writing so the class name  
**[2:56:05]** inside is going to be space- y-8 and w-  
**[2:56:09]** full like this great so I'm just going  
**[2:56:12]** to move it back great and now inside of  
**[2:56:14]** this form uh I just want to make sure  
**[2:56:16]** that you can see this so space- y -8 and  
**[2:56:18]** w- full very simple uh and now inside  
**[2:56:21]** let's go ahead and create a div with a  
**[2:56:23]** class name of grid grid ds-3 and GAP d8  
**[2:56:28]** so I want uh my fields to be in a grid  
**[2:56:31]** uh it won't make sense now because we're  
**[2:56:34]** just going to have one input which is  
**[2:56:35]** the name but later when we make products  
**[2:56:38]** and categories they're going to have a  
**[2:56:40]** lot of inputs so it doesn't make sense  
**[2:56:42]** to make the inputs fill the entire  
**[2:56:44]** screen instead I want to create a grid  
**[2:56:46]** of only I don't know three  
**[2:56:48]** uh uh three inputs in a row or something  
**[2:56:50]** like that so let's go ahead and actually  
**[2:56:53]** add the form field now which you can  
**[2:56:54]** also import from add/ components uh UI  
**[2:56:57]** form so make sure you do that and Inside  
**[2:57:01]** Yes form field is a self closing tag  
**[2:57:03]** don't forget that so self closing tag  
**[2:57:05]** like this now let's give it a control  
**[2:57:08]** prop which comes uh from form. control  
**[2:57:12]** and let's give it a name of name so this  
**[2:57:16]** name is referring to the property is to  
**[2:57:18]** control in our case it matches the name  
**[2:57:22]** because that's what we have in our  
**[2:57:23]** database for our store it has a name  
**[2:57:25]** field so just by accident this is called  
**[2:57:28]** name this is called name our types is  
**[2:57:30]** called name but yes this is correct  
**[2:57:32]** that's what it's referring to uh and  
**[2:57:35]** then we're going to have the render  
**[2:57:37]** field uh which is going to immediately  
**[2:57:39]** destructure the field and it's going to  
**[2:57:42]** return a jsx like this which is going to  
**[2:57:46]** be a form item which you can also import  
**[2:57:48]** from at/ components UI form uh like this  
**[2:57:53]** and this form item is also going to have  
**[2:57:55]** form  
**[2:57:56]** label the the import is the same and I'm  
**[2:57:59]** going to write name in here so just make  
**[2:58:01]** sure that you have the form the form  
**[2:58:04]** field form item and form label uh  
**[2:58:07]** imported from s/ components UI form uh  
**[2:58:10]** great and now I'm going to add form  
**[2:58:12]** control same import uh and I'm going to  
**[2:58:16]** add input from at/ component UI input so  
**[2:58:19]** I just added the uh form control and  
**[2:58:22]** input right here great so input is a  
**[2:58:25]** self closing tag and it's going to be  
**[2:58:28]** disabled if we are  
**[2:58:30]** loading otherwise the placeholder uh is  
**[2:58:33]** going to be store name and let's see  
**[2:58:36]** what else we can add here well we have  
**[2:58:38]** to spread the field this way our input  
**[2:58:41]** uh gets all the uh on change on blur and  
**[2:58:45]** values and you can see how my name is  
**[2:58:47]** out of fill that's because I've passed  
**[2:58:49]** in the initial values uh right here  
**[2:58:52]** which is the initial data which comes  
**[2:58:54]** from my page which is the store which  
**[2:58:57]** holds the name test store three perfect  
**[2:59:00]** so that's exactly uh what we want now  
**[2:59:04]** that we have that let's just go below  
**[2:59:05]** this div but inside of this native HTML  
**[2:59:09]** element form and add a button component  
**[2:59:13]** like this which is going to say save  
**[2:59:15]** changes like this and I'm just going to  
**[2:59:18]** give it a disabled  
**[2:59:20]** prop of loading class name of ml- AO  
**[2:59:25]** because I wanted  
**[2:59:27]** uh okay uh perhaps it's not doing  
**[2:59:29]** anything yeah so maybe we don't need it  
**[2:59:31]** but I'm just going to leave it and a  
**[2:59:32]** type of  
**[2:59:34]** submit uh great uh so you can actually  
**[2:59:38]** go ahead and try and click save and you  
**[2:59:40]** can see how we have our name uh required  
**[2:59:42]** and if you refresh it out of fills great  
**[2:59:45]** and one thing that's missing below this  
**[2:59:46]** form control let's also platform message  
**[2:59:49]** another thing we can import from as/  
**[2:59:50]** components UI form so that way if you  
**[2:59:53]** try and remove your name and click save  
**[2:59:55]** you can see that you get a proper uh  
**[2:59:57]** error right here so form form contr form  
**[3:00:00]** field item label and message from UI  
**[3:00:02]** form input from UI input make sure you  
**[3:00:05]** didn't accidentally import something  
**[3:00:07]** from radic uh great now that we have uh  
**[3:00:11]** all of these  
**[3:00:12]** things uh we can actually go ahead uh  
**[3:00:15]** and try and consol log our data so I'm  
**[3:00:18]** going to go ahead and expand this right  
**[3:00:21]** here I'm going to change this to test  
**[3:00:24]** store update and I'm going to click save  
**[3:00:27]** changes and there we go you can see that  
**[3:00:29]** I have a conso log of my new changes  
**[3:00:32]** perfect that's exactly what we want and  
**[3:00:34]** in the next part we're going to actually  
**[3:00:37]** uh create the API call which is going to  
**[3:00:39]** update our store uh one more thing I  
**[3:00:42]** want to do before we move on is uh use  
**[3:00:44]** this loading prop also on this button  
**[3:00:48]** remember that I Tred to add the disabled  
**[3:00:50]** prop but then I remember that I have  
**[3:00:51]** nothing to disable it by so now I can do  
**[3:00:54]** that so in this destructive icon right  
**[3:00:56]** here you can do that now and the on  
**[3:00:58]** click is actually uh going to trigger  
**[3:01:00]** set open to True like this because our  
**[3:01:04]** open is going to control the Alert model  
**[3:01:06]** which we're going to add uh here but  
**[3:01:09]** later not now uh great so now we have to  
**[3:01:13]** create the API routes which this form is  
**[3:01:16]** going to submit the dat 2 so let's go  
**[3:01:19]** ahead I'm going to collapse everything  
**[3:01:21]** here I'm going to go into my app folder  
**[3:01:23]** into API and inside the stores folder  
**[3:01:26]** I'm going to create a new folder store  
**[3:01:28]** ID like this so this is where we are  
**[3:01:30]** going to Target the individual store and  
**[3:01:33]** inside route. DS and we are going to  
**[3:01:36]** create two routes in here first one is  
**[3:01:38]** going to be the patch route which is  
**[3:01:40]** going to be used to update the store and  
**[3:01:42]** the second one is going to be the delete  
**[3:01:44]** route which is going to be used when we  
**[3:01:46]** click this delete button right here so  
**[3:01:48]** let's go ahead and write export  
**[3:01:50]** asynchronous function patch which is  
**[3:01:53]** going to accept the uh request which is  
**[3:01:56]** a type of request like this uh and it's  
**[3:01:59]** also going to accept the parameters so  
**[3:02:01]** params you can destructure it and type  
**[3:02:04]** it's going to be parms with which holds  
**[3:02:06]** an object and has a store ID which is a  
**[3:02:08]** type of string like this how do we have  
**[3:02:11]** this store ID where did these parms  
**[3:02:13]** magically come from well these parms are  
**[3:02:15]** always available in here and the store  
**[3:02:18]** ID comes from the folder name which is  
**[3:02:20]** automatically in the route name so now  
**[3:02:23]** we can go ahead and open our try and  
**[3:02:24]** catch  
**[3:02:25]** block let's get the error right here and  
**[3:02:28]** we are going to do the same thing we did  
**[3:02:30]** in stores route. TS so we're going to  
**[3:02:33]** make this kind of console log so you can  
**[3:02:35]** copy it from here and just paste it here  
**[3:02:38]** and instead of stores post it's going to  
**[3:02:39]** be store post uh sorry it's actually  
**[3:02:42]** going to be store patch like this so  
**[3:02:46]** this tells us okay this is the  
**[3:02:47]** individual store the patch method so  
**[3:02:50]** when you see this in your terminal you  
**[3:02:52]** know this is where the error is coming  
**[3:02:54]** from it's going to help you so when you  
**[3:02:56]** see the individual store you know okay I  
**[3:02:59]** have to look inside the store ID folder  
**[3:03:01]** and when you see the stores you know  
**[3:03:03]** okay I have to look in this stores  
**[3:03:05]** folder route uh great and now let's  
**[3:03:08]** actually go ahead and return this new  
**[3:03:11]** next response from next server you can  
**[3:03:13]** import that at the top let's write  
**[3:03:16]** internal error  
**[3:03:18]** and let's give it a status of  
**[3:03:20]** 500 like this uh great and now in here  
**[3:03:24]** we have to check if we are authenticated  
**[3:03:27]** to update this store so  
**[3:03:30]** const get the user ID from out which you  
**[3:03:33]** can import from clerk if there is no  
**[3:03:36]** user ID in that case uh you can return  
**[3:03:40]** new next  
**[3:03:43]** response we're going to write  
**[3:03:45]** unauthenticated  
**[3:03:47]** and I'm going to give it a status of  
**[3:03:50]** 401 like this perfect now let's extract  
**[3:03:54]** uh the body from our request so const  
**[3:03:57]** body is equal to await request actually  
**[3:04:00]** rec. Json like this and let's D  
**[3:04:03]** structure the name from the body like  
**[3:04:07]** this perfect so we solve the case if we  
**[3:04:10]** don't have the user ID now let's solve  
**[3:04:12]** if we don't have a name so if user  
**[3:04:14]** decided somehow bypass our front end  
**[3:04:16]** validation using Zod and passed in an  
**[3:04:19]** empty name we're going to return new  
**[3:04:21]** next  
**[3:04:22]** response name is required and give it a  
**[3:04:26]** status of  
**[3:04:27]** 400 like this uh great and lastly we're  
**[3:04:31]** going to check if there is no params  
**[3:04:33]** that store ID so if store ID was not  
**[3:04:35]** passed in that case return new next  
**[3:04:38]** response store ID is  
**[3:04:41]** required and give it a status of 400 as  
**[3:04:46]** well great and now let's go ahead uh and  
**[3:04:50]** find and update our store so cons store  
**[3:04:53]** is equal to O8 Prisma db. update many  
**[3:04:57]** and before we continue let's import our  
**[3:04:59]** Prisma DB so import Prisma DB from at/  
**[3:05:03]** lib Prisma DB right here and go ahead  
**[3:05:06]** and open this update menu uh right here  
**[3:05:09]** but it's not prism db. update menu it's  
**[3:05:12]** actually store my apologies and inside  
**[3:05:15]** first let's find where so where ID is  
**[3:05:18]** equal to params that store ID and where  
**[3:05:21]** user ID is equal to user ID and we have  
**[3:05:24]** to pass in the data which we are going  
**[3:05:25]** to update in that in our case that is  
**[3:05:27]** just going to be the name like this and  
**[3:05:30]** then all we have to do is return new  
**[3:05:33]** next response actually we don't have to  
**[3:05:35]** initiate it with new because we're going  
**[3:05:37]** to use Json method so next responsejson  
**[3:05:41]** store like that perfect and now that we  
**[3:05:45]** have this we are ready  
**[3:05:48]** uh to create our delete method as well  
**[3:05:50]** so let's go ahead uh and let's well we  
**[3:05:53]** can just copy this entire thing so I'm  
**[3:05:54]** going to copy this entire patch function  
**[3:05:56]** and I'm going to paste it here and I'm  
**[3:05:58]** going to rename this to delete like this  
**[3:06:01]** I'm going to go in my uh error first and  
**[3:06:03]** I'm just going to remove this store  
**[3:06:05]** patch to store delete like this perfect  
**[3:06:09]** so in our case for the delete function  
**[3:06:12]** it's actually not going to have a body  
**[3:06:13]** so inside your delete function you can  
**[3:06:15]** remove the body and you can remove the  
**[3:06:16]** destructuring the body and you can also  
**[3:06:18]** remove this check uh for the body as  
**[3:06:21]** well and this store is actually not  
**[3:06:23]** going to work with update menu instead  
**[3:06:25]** it's going to be delete man like this  
**[3:06:28]** meaning that we don't have the data  
**[3:06:30]** object right here perfect and yeah you  
**[3:06:32]** can still uh send it back in Json uh so  
**[3:06:35]** why am I using delete many and why am I  
**[3:06:37]** not using delete well you can see we  
**[3:06:40]** have an error here because user ID is  
**[3:06:42]** not unique so we have to use delete menu  
**[3:06:44]** for this prompt to work perfect and  
**[3:06:47]** that's we now have our delete function  
**[3:06:49]** and we now have our patch function one  
**[3:06:51]** more thing I want to mention to you is  
**[3:06:53]** that when you are adding this request  
**[3:06:55]** and this params don't accidentally  
**[3:06:58]** remove this request because it's not  
**[3:07:00]** used there are no errors being thrown  
**[3:07:02]** here but this will not work that's  
**[3:07:04]** because the parameter the parameters is  
**[3:07:06]** only available in the second argument of  
**[3:07:08]** this delete function not in the first  
**[3:07:10]** one so even though we use we don't use  
**[3:07:12]** the request we still need to add it here  
**[3:07:14]** if you want to you can add an underscore  
**[3:07:16]** like this to uh to tell you that it's  
**[3:07:19]** unused but it's it's kind of a  
**[3:07:21]** convention to do something like that but  
**[3:07:22]** you don't have to and same thing goes if  
**[3:07:24]** you're using the request you can't  
**[3:07:26]** accidentally switch places with it so it  
**[3:07:28]** has to be the second argument uh perfect  
**[3:07:31]** so we have both of this ready right now  
**[3:07:33]** so we can go back in our settings form  
**[3:07:35]** now so I'm going to go in my dashboard  
**[3:07:38]** routes settings uh components settings  
**[3:07:41]** form like this and I'm going to modify  
**[3:07:44]** this uh on submit to do something else  
**[3:07:47]** so so I'm going to open a try and catch  
**[3:07:50]** block let's get the error first and what  
**[3:07:52]** I'm going to do is toast which you can  
**[3:07:55]** import from react D hot- toast so I'm  
**[3:07:58]** going to immediately move this uh to the  
**[3:08:00]** top right here and I'm going to call  
**[3:08:03]** Toast that error something went wrong  
**[3:08:08]** like this perfect and I'm also going to  
**[3:08:10]** add a finally here the finally is going  
**[3:08:12]** to reset the loading to false so in try  
**[3:08:16]** I'm going to add set loading to True  
**[3:08:18]** like this after that I'm going to call  
**[3:08:20]** await axis. patch and of course we have  
**[3:08:25]** to import axis so let's go ahead and add  
**[3:08:28]** that import axis from  
**[3:08:31]** axis like that and now we have the axis  
**[3:08:34]** patch and we are going to Point open  
**[3:08:37]** btic so SL API SL  
**[3:08:41]** stores and now we have to pass in uh the  
**[3:08:43]** store ID so in order to get that we have  
**[3:08:46]** to get our params so go ahead and add  
**[3:08:48]** con params is equal to use params from  
**[3:08:50]** next SL navigation like this make sure  
**[3:08:53]** you've added this so you can see my  
**[3:08:55]** import right here and I'm just going to  
**[3:08:57]** move it to the top with the Global  
**[3:08:59]** Imports okay so I have that and I'm also  
**[3:09:02]** going to need a router so const router  
**[3:09:04]** is equal to use router also from next SL  
**[3:09:07]** navigation so make sure you import that  
**[3:09:09]** from next SL navigation and not next SL  
**[3:09:12]** router that's an incorrect way of doing  
**[3:09:14]** it great now that I have that I can open  
**[3:09:17]** an object here and write par. store ID  
**[3:09:20]** and I can pass in the data like that so  
**[3:09:23]** I'm going to go to/ API SL stores store  
**[3:09:27]** ID which is the exact route that we  
**[3:09:29]** defined SL API SL stores SL store ID and  
**[3:09:33]** we are going to Target this patch  
**[3:09:36]** function right here so let's go back in  
**[3:09:38]** settings form here right now after this  
**[3:09:42]** has been complete we're going to call  
**[3:09:44]** router.  
**[3:09:45]** refresh this is going to uh kind of  
**[3:09:48]** resynchronize uh This Server component  
**[3:09:51]** right here which fetches our store and  
**[3:09:54]** it's going to call it again so that way  
**[3:09:56]** we're going to get new initial data  
**[3:09:58]** which is going to be the data we just  
**[3:10:01]** updated and after that I'm going to fire  
**[3:10:04]** toast.  
**[3:10:05]** success store  
**[3:10:08]** updated just like this perfect let's go  
**[3:10:11]** ahead and try this I'm going to refresh  
**[3:10:13]** everything and I'm going to uh change  
**[3:10:15]** this name from test store to test update  
**[3:10:18]** and click save  
**[3:10:19]** changes and there we go store has been  
**[3:10:22]** updated and you can see how my  
**[3:10:24]** navigation bar now shows taste uh test  
**[3:10:27]** update and if I refresh entirely you can  
**[3:10:29]** see that that is now the default value  
**[3:10:31]** here perfect now what we have to do is  
**[3:10:34]** we have to create a model which is going  
**[3:10:36]** to uh fire when I click on this delete  
**[3:10:39]** button right here so let's go into our  
**[3:10:42]** components folder I'm going to close  
**[3:10:44]** everything in components in models  
**[3:10:46]** create the new file alert DM model. DSX  
**[3:10:50]** like this let's mark this as use client  
**[3:10:53]** and let's go ahead and write xort const  
**[3:10:55]** Alert model like  
**[3:10:58]** this perfect and now let's write the  
**[3:11:01]** interface so  
**[3:11:03]** interface Alert model props it's going  
**[3:11:06]** to take is open which is a Boolean it's  
**[3:11:09]** going to take on  
**[3:11:10]** close which is going to be an empty void  
**[3:11:14]** it's going to take on confirm which  
**[3:11:16]** going to be an empty void as well and  
**[3:11:18]** loading which is a Boolean like this and  
**[3:11:22]** then you can assign these props right  
**[3:11:23]** here so react. FC Alert model props like  
**[3:11:27]** that and D structure all of those so is  
**[3:11:29]** open on close on confirm and loading  
**[3:11:33]** great so now that we have that uh we can  
**[3:11:37]** go ahead and add some other things here  
**[3:11:39]** so const is mounted set is mounted is  
**[3:11:43]** going to be equal to use  
**[3:11:45]** State pulse I imported use state from  
**[3:11:49]** react right here so you might be  
**[3:11:51]** familiar with this we already did this  
**[3:11:53]** in providers in model provider but since  
**[3:11:57]** our Alert model is not going to work the  
**[3:12:00]** same way our store model is meaning that  
**[3:12:02]** I will not add it here that means that  
**[3:12:05]** it's not going to be protected by this  
**[3:12:07]** is Mount trick for hydration so I have  
**[3:12:09]** to do that manually again inside of here  
**[3:12:12]** so use effect also import it from react  
**[3:12:15]** go ahead and open that make sure to add  
**[3:12:19]** the dependency array and I'm going to  
**[3:12:21]** add set is mounted to True like that and  
**[3:12:25]** in here I'm just going to check if we  
**[3:12:27]** are not  
**[3:12:29]** mounted return null like that otherwise  
**[3:12:33]** we can go ahead and return the actual uh  
**[3:12:36]** model component so return model which  
**[3:12:39]** you can inut from do /ui model but you  
**[3:12:42]** already know that I'm going to replace  
**[3:12:43]** this to  
**[3:12:45]** components great so now we have uh the  
**[3:12:48]** model and inside let's just assign some  
**[3:12:52]** props to it first so title is going to  
**[3:12:54]** be R you  
**[3:12:56]** sure like that and description is going  
**[3:12:59]** to be this action cannot be  
**[3:13:03]** undone is open is going to be controlled  
**[3:13:06]** by his open prop and on close is going  
**[3:13:09]** to be controlled by on close like that  
**[3:13:11]** and inside I'm going to open a div with  
**[3:13:13]** a class name of padding top six space  
**[3:13:16]** that -  
**[3:13:17]** X-2 Flex items D Center justify D end  
**[3:13:23]** and I'm also uh going to add uh w- full  
**[3:13:28]** which which ensures that this div fills  
**[3:13:30]** the entire width of the model body and  
**[3:13:33]** inside I'm going to add a button which  
**[3:13:35]** you can import uh from. UI button but of  
**[3:13:39]** course I'm going to replace that with  
**[3:13:40]** add/  
**[3:13:42]** component this button is going to say  
**[3:13:44]** cancel it's going to be disabled if we  
**[3:13:46]** are loading which is a prop and variant  
**[3:13:50]** whoops is going to be outline like that  
**[3:13:52]** and on click is going to be triggering  
**[3:13:56]** the close functionality the other button  
**[3:13:59]** is going to be continue and this button  
**[3:14:02]** is also going to be disabled if we are  
**[3:14:06]** loading variant for this one is going to  
**[3:14:09]** be  
**[3:14:12]** destructive okay let me just see how do  
**[3:14:15]** you spell destructive  
**[3:14:17]** like this okay and on click we're going  
**[3:14:20]** to call on  
**[3:14:22]** confirm great so now we have uh that  
**[3:14:25]** model and it is ready to be used so  
**[3:14:28]** let's go back uh in our settings form  
**[3:14:30]** now so go into the app folder inside  
**[3:14:34]** dashboard store ID routes settings  
**[3:14:36]** components settings form and inside of  
**[3:14:39]** this fragment we're going to add the  
**[3:14:42]** Alert model like this from add/  
**[3:14:44]** components / models Alert model like  
**[3:14:46]** that so I added it right here Alert  
**[3:14:49]** model great now that I have that I can  
**[3:14:53]** use uh the fields inside so this open is  
**[3:14:57]** going to be controlled by open like that  
**[3:15:00]** on close is going to trigger the set  
**[3:15:02]** open to false so I already have this uh  
**[3:15:06]** right here in this  
**[3:15:07]** state great great and now on confirm is  
**[3:15:10]** going to be empty function for now and  
**[3:15:13]** loading is going to be loading like this  
**[3:15:16]** so let's go ahead and let's see what  
**[3:15:18]** happens now so once I click this delete  
**[3:15:20]** button you can see that I have a prompt  
**[3:15:22]** are you sure this action cannot be  
**[3:15:23]** undone perfect that's exactly what I  
**[3:15:26]** want what we have to do now is connect  
**[3:15:28]** this continue button to actually delete  
**[3:15:30]** the button uh to delete the store and we  
**[3:15:33]** do have an API route for that in the  
**[3:15:35]** store ID because we just created it  
**[3:15:37]** right here so let's go ahead let's go  
**[3:15:39]** into our settings form and let's create  
**[3:15:41]** our on delete function so const on  
**[3:15:44]** delete it's going to be an asynchronous  
**[3:15:47]** Arrow function let's go ahead and open a  
**[3:15:49]** try and catch block so I'm going to  
**[3:15:51]** catch the error here I'm going to write  
**[3:15:52]** toast. error and I'm going to write make  
**[3:15:55]** sure you removed all products and  
**[3:15:59]** categories first that is because we're  
**[3:16:02]** going to uh it's not going to be  
**[3:16:05]** possible to delete the store if you have  
**[3:16:07]** active categories and products and  
**[3:16:09]** everything inside it's going to be a  
**[3:16:11]** safety mechanism uh we did not manually  
**[3:16:14]** do this so if you look at my delete  
**[3:16:16]** function I don't check for that anywhere  
**[3:16:19]** but the way we are going to create our  
**[3:16:21]** relations in the schema Prisma file is  
**[3:16:24]** going to control how the relations will  
**[3:16:26]** be able to get deleted right now we have  
**[3:16:28]** no relations in this store yet so we  
**[3:16:31]** won't ever get that error but later on  
**[3:16:33]** we're going to add relations to this  
**[3:16:35]** store such as products and billboards  
**[3:16:37]** and categories if you want to uh you can  
**[3:16:40]** add a special on delete Cascade to that  
**[3:16:42]** relation so it's going to enable you to  
**[3:16:44]** delete the store and it's going to  
**[3:16:46]** delete all the products and categories  
**[3:16:48]** and everything along with it but for  
**[3:16:50]** safety features uh I'm going to do  
**[3:16:52]** something a bit different in this  
**[3:16:53]** tutorial and I'm going to explain that  
**[3:16:54]** again but I just wanted to explain why  
**[3:16:56]** am I throwing this error right here how  
**[3:16:59]** do I know that's going to happen great  
**[3:17:01]** and now in the finally right here let's  
**[3:17:03]** add set loading to be false and set open  
**[3:17:08]** to be false again so we close the model  
**[3:17:10]** after this uh great now in the try let's  
**[3:17:12]** add the set loading to be true and let's  
**[3:17:15]** call await axus do delete go ahead and  
**[3:17:19]** open backx SL API SL stores slash open  
**[3:17:24]** special Object parames Store ID like  
**[3:17:27]** this and then router. refresh so we do  
**[3:17:31]** the same thing as when we update  
**[3:17:33]** something and then router. push we're  
**[3:17:36]** just going to push to the slash route  
**[3:17:38]** because our slash route is the root  
**[3:17:41]** right here and once we get to the slash  
**[3:17:43]** we get in this layout and in here we're  
**[3:17:45]** going to check if there is any other  
**[3:17:47]** existing store so after we delete this  
**[3:17:50]** store what's going to do is going to  
**[3:17:52]** default to this new store and if we then  
**[3:17:54]** delete the new store it's going to  
**[3:17:56]** default to uh the page inside root which  
**[3:18:00]** triggers the store model so it's going  
**[3:18:03]** to ask us hey you need to create your  
**[3:18:04]** first store all right so now that we  
**[3:18:07]** have that all we have to do is write  
**[3:18:09]** toast. success store deleted like this  
**[3:18:13]** perfect let's go ahead and now use this  
**[3:18:16]** on delete instead of this empty Arrow  
**[3:18:18]** function here so I'm going to expand  
**[3:18:21]** this a little bit I'm going to go ahead  
**[3:18:23]** and uh try and delete this test update  
**[3:18:26]** so I'm going to click  
**[3:18:28]** continue and there we go store has been  
**[3:18:30]** deleted and you can see I'm redirected  
**[3:18:32]** back to root and now I'm in the new  
**[3:18:35]** store right here and there is no deleted  
**[3:18:37]** store so let's go ahead and delete this  
**[3:18:39]** store as well and see what happens I'm  
**[3:18:41]** going to get redirected back and you can  
**[3:18:44]** see I cannot close this window because I  
**[3:18:46]** need to have at least one store so I'm  
**[3:18:48]** going to call this existing store and  
**[3:18:51]** I'm going to create it and that's it we  
**[3:18:54]** finished our settings and now we can  
**[3:18:56]** update this store to let's say choose  
**[3:18:59]** store and save the changes it's  
**[3:19:02]** immediately reflected right here and I  
**[3:19:04]** can also try and delete it one more  
**[3:19:07]** thing I want to add is just in this nov  
**[3:19:09]** bar currently we have no way of going  
**[3:19:10]** back to the dashboard so we can only  
**[3:19:12]** select settings so I just want to  
**[3:19:13]** quickly add that for that we have to go  
**[3:19:16]** in our main nav component so go ahead go  
**[3:19:20]** into components main nav and like you  
**[3:19:23]** added this route go ahead and copy it  
**[3:19:25]** just uh above it and the route is going  
**[3:19:29]** to be just SL store ID the active is  
**[3:19:32]** going to be just SL store ID and the  
**[3:19:34]** label will be overview or you can name  
**[3:19:37]** it home or dashboard practically it  
**[3:19:40]** doesn't matter but I just want you to be  
**[3:19:43]** able to redirect to this right here and  
**[3:19:45]** one last thing we have have to add to  
**[3:19:47]** this settings page is uh a little alert  
**[3:19:50]** right here at the bottom which is going  
**[3:19:52]** to show the environment key which is  
**[3:19:54]** going to be very useful later on when we  
**[3:19:56]** connect to the front end so go ahead and  
**[3:20:00]** go in shet CN UI and find the alert  
**[3:20:03]** component and here we have the CLI to  
**[3:20:05]** install this so I'm going to copy this  
**[3:20:07]** for npm I'm going to go in my terminal  
**[3:20:10]** right here and this is the command so  
**[3:20:12]** MPX shat cn- at latest ADD alert  
**[3:20:17]** press enter and confirm that you want to  
**[3:20:20]** install it and that's it that's going to  
**[3:20:22]** add uh this component you can go ahead  
**[3:20:24]** and run Dev  
**[3:20:25]** again I'm going to refresh my page so  
**[3:20:28]** everything is up to date I'm going to  
**[3:20:30]** close everything and I'm going to go in  
**[3:20:32]** my components in my UI and I'm going to  
**[3:20:35]** create another component which is going  
**[3:20:37]** to use this alert it's going to be  
**[3:20:38]** called API alert so API D alert. DSX  
**[3:20:43]** like this great so let's go ahead and  
**[3:20:46]** create uh an interface for this so  
**[3:20:48]** interface API alert props like this we  
**[3:20:52]** need the title which is a string we need  
**[3:20:55]** description which is a string and we  
**[3:20:57]** need a variant which is a type of public  
**[3:21:01]** or a type of admin because we are going  
**[3:21:04]** to also reuse this API alert for all of  
**[3:21:07]** those routes which will be shown in the  
**[3:21:09]** products tab in the category stab a  
**[3:21:11]** bunch of other stuff so I just quickly  
**[3:21:13]** want to show you what I'm talking about  
**[3:21:15]** I'm talking about this component right  
**[3:21:17]** here this is what we are building right  
**[3:21:18]** now so we can give it a title we can  
**[3:21:20]** give it a description and we can copy  
**[3:21:22]** that and you can see how here I use it  
**[3:21:24]** on the settings for the environment  
**[3:21:25]** variable but in the products for example  
**[3:21:28]** uh I use it uh for API routes so that's  
**[3:21:31]** what I'm talking  
**[3:21:32]** about okay so now that we have that we  
**[3:21:35]** can continue developing this uh after we  
**[3:21:37]** have the API alert props let's go ahead  
**[3:21:39]** and write a text map so con text map is  
**[3:21:42]** going to be a  
**[3:21:44]** record the first argument is going to be  
**[3:21:47]** API alert props we're going to pick  
**[3:21:50]** variant from it like this the second  
**[3:21:53]** argument is going to be string like that  
**[3:21:56]** so go ahead and open that object and  
**[3:21:58]** we're going to write public to be public  
**[3:22:02]** admin to be admin like that and we're  
**[3:22:06]** going to do a very simple same thing for  
**[3:22:08]** the variant map so you can go ahead and  
**[3:22:10]** copy this and paste it and rename this  
**[3:22:12]** variant map and in this case the public  
**[3:22:17]** is going to map to secondary and the  
**[3:22:19]** admin is going to map to  
**[3:22:22]** destructive like that great now let's go  
**[3:22:25]** ahead and continue developing our  
**[3:22:27]** component so export const AP alert is  
**[3:22:30]** the react functional component which  
**[3:22:32]** takes in the AP alert props like that  
**[3:22:36]** let's go ahead and destructure the props  
**[3:22:38]** so title  
**[3:22:41]** description uh and  
**[3:22:45]** variant which by default is public like  
**[3:22:48]** that and let's go ahead and return this  
**[3:22:51]** like this and I'm going to go ahead and  
**[3:22:54]** write return alert from do/ alert but  
**[3:22:59]** I'm going to remap it to slash  
**[3:23:01]** components slui alert like this and then  
**[3:23:04]** inside what I'm going to do is I'm going  
**[3:23:07]** to add a server icon from Lucid react  
**[3:23:10]** and I'm going to move that to the top  
**[3:23:12]** like this it's a self closing tab I'm  
**[3:23:14]** going to give it a class name of h-4  
**[3:23:18]** W-4 and while we are doing this we can  
**[3:23:21]** already go ahead uh in our app dashboard  
**[3:23:25]** routes settings components settings form  
**[3:23:28]** and what I want to do is just below this  
**[3:23:30]** form I'm going to add a separator again  
**[3:23:33]** we already have that imported and I'm  
**[3:23:34]** going to add API alert like this and I'm  
**[3:23:37]** going to give it a title of test and a  
**[3:23:40]** description of test description so I  
**[3:23:44]** just want you to see what we're building  
**[3:23:46]** here so you can see the render great  
**[3:23:48]** let's go back in API alert and let's  
**[3:23:51]** continue uh developing this so we have  
**[3:23:53]** the server icon now and now let's give  
**[3:23:54]** it the alert title which is also  
**[3:23:56]** something you can import from at/  
**[3:23:58]** component slui alert great and inside  
**[3:24:01]** I'm going to render the title like this  
**[3:24:03]** now you can see how test has appeared  
**[3:24:05]** here let's go ahead and let's give this  
**[3:24:06]** a class name of flex items D Center and  
**[3:24:10]** GAP dx-2 like that and inside of this  
**[3:24:13]** alert title I'm going to give it a badge  
**[3:24:16]** so for that we have to go and find the  
**[3:24:18]** badge in Shad CN UI and I'm going to use  
**[3:24:21]** this command for npm to add it to our  
**[3:24:24]** components let's go ahead and run npx  
**[3:24:27]** shat cn- UI at latest add badge and  
**[3:24:31]** press enter confirm and that's it you  
**[3:24:33]** can run the project again and if you  
**[3:24:35]** shut it down just remember to refresh  
**[3:24:38]** and now we can go ahead and add the  
**[3:24:40]** badge right here fromt SL badge and I'm  
**[3:24:43]** just going to remap it to components  
**[3:24:45]** slui like this great inside I'm going to  
**[3:24:49]** render this the uh text map so go ahead  
**[3:24:53]** and write text map and I'm going to pass  
**[3:24:57]** in the variant so that's why I created  
**[3:25:00]** this map because the only variants  
**[3:25:02]** available are going to be public and  
**[3:25:03]** admin because our routes will be  
**[3:25:06]** available either to public like get  
**[3:25:08]** routes or they will be admin routes for  
**[3:25:10]** patch and delete and post so that's why  
**[3:25:13]** I wanted to do this cool little uh MTH  
**[3:25:16]** app to show you how you can create uh  
**[3:25:18]** safe objects with typescript using  
**[3:25:21]** existing props great and alongside this  
**[3:25:25]** badge displaying the text inside I'm  
**[3:25:28]** also going to go ahead and give it a  
**[3:25:30]** variant and this variant is going to be  
**[3:25:32]** the variant map passing in the variant  
**[3:25:35]** like this there we go uh and let's just  
**[3:25:39]** quickly see uh why this is not  
**[3:25:42]** working yes that's because uh in this  
**[3:25:45]** variant map I Define that the second  
**[3:25:47]** thing can be any string that's not true  
**[3:25:50]** so the badge variant only takes  
**[3:25:52]** secondary destructive default and  
**[3:25:54]** outline so let's go ahead and remove  
**[3:25:56]** this and instead I'm going to write  
**[3:25:58]** badge props which I can import from add  
**[3:26:00]** components UI uh badge like this and I'm  
**[3:26:03]** going to pick the variant from here  
**[3:26:06]** there we go so I'm going to expand a  
**[3:26:08]** little bit so you can see how my variant  
**[3:26:10]** map now looks so it's a record the first  
**[3:26:13]** uh string right here is either public or  
**[3:26:15]** admin and the second can be something in  
**[3:26:18]** the choice of badge props variant like  
**[3:26:20]** that and now the error Here Is Gone  
**[3:26:23]** perfect and now we are finished with the  
**[3:26:25]** alert title let's go ahead and ADD alert  
**[3:26:28]** description I imported the alert  
**[3:26:31]** description from at/ components UI alert  
**[3:26:34]** inside I'm going to go ahead and add a  
**[3:26:37]** code element which is a native HTML  
**[3:26:39]** element and inside I'm going to write  
**[3:26:41]** description like this so now let's go  
**[3:26:44]** ahead uh and let's actually add  
**[3:26:46]** uh some class names for this code so  
**[3:26:48]** class name inside it's going to  
**[3:26:51]** be uh relative rounded BG Das  
**[3:26:57]** muted PX is going to be 0.3 R like this  
**[3:27:03]** py is going to be 0.2 RM like that font  
**[3:27:08]** is going to be mono so it's a bit  
**[3:27:11]** robotic text is going to be small and  
**[3:27:14]** font is going to be semi  
**[3:27:16]** like this great so I'm going to expand  
**[3:27:20]** this one more time so you can see the  
**[3:27:21]** entire code so relative rounded BG muted  
**[3:27:24]** PX py font mono text SM and font semi  
**[3:27:29]** Boldt perfect now let's add a class name  
**[3:27:32]** to this alert description I'm going to  
**[3:27:34]** give it a margin top four Flex items D  
**[3:27:37]** Center and justify Dash between like  
**[3:27:41]** this and just below this code I'm going  
**[3:27:43]** to add a button you can import that from  
**[3:27:45]** SL button but I'm going to change it to  
**[3:27:49]** components slui like this great so now  
**[3:27:53]** that I have the button inside I'm going  
**[3:27:54]** to go ahead and add a copy icon from  
**[3:27:57]** Lucid react right here along with the  
**[3:27:59]** server icon and it's a self closing tag  
**[3:28:02]** and I'm going to give it a class name of  
**[3:28:05]** h-4 and  
**[3:28:06]** W-4 great let's give this button a  
**[3:28:09]** variant of  
**[3:28:10]** outline size small or icon depending on  
**[3:28:14]** what you want to use and on click click  
**[3:28:16]** we're going to go ahead and for now give  
**[3:28:18]** it an empty function like this so you  
**[3:28:20]** can see how we have this icon uh right  
**[3:28:23]** here so let's go ahead and actually  
**[3:28:25]** create this on click function what we're  
**[3:28:28]** going to do is we're going to add a copy  
**[3:28:30]** function so const on copy it's going to  
**[3:28:33]** be uh accepting a description which is a  
**[3:28:36]** type of string like  
**[3:28:38]** this and inside what I'm going to do is  
**[3:28:41]** called Navigator do  
**[3:28:43]** clipboard. WR text  
**[3:28:46]** description like this and I'm going to  
**[3:28:48]** call toast from react hot toast and I'm  
**[3:28:51]** going to move that to the top right  
**[3:28:54]** here so to. success is going to be uh  
**[3:28:59]** API route  
**[3:29:01]** copied to the  
**[3:29:05]** clipboard like that and then we can use  
**[3:29:08]** this on  
**[3:29:09]** copy like this and paste it here and I'm  
**[3:29:13]** going to refresh and you can see right  
**[3:29:14]** now in my disc destion I've passed in  
**[3:29:17]** the test description oh my apologies  
**[3:29:20]** this is going to be an arrow function  
**[3:29:22]** like  
**[3:29:23]** this which is then just going to pass in  
**[3:29:25]** the description or actually we don't  
**[3:29:28]** have to do that so you can do this yeah  
**[3:29:30]** this works but technically you can do on  
**[3:29:32]** copy and you can just use the  
**[3:29:35]** description from here so no need for  
**[3:29:37]** this you can just use the description  
**[3:29:39]** it's going to be the same thing my  
**[3:29:41]** apologies great so now that you have  
**[3:29:43]** that you can see that in my settings  
**[3:29:45]** form  
**[3:29:46]** I'm just going to pass this a variant  
**[3:29:48]** public like this so the error goes away  
**[3:29:50]** so let's see in my settings form I added  
**[3:29:53]** this API alert to the  
**[3:29:55]** bottom I give it a title of test and a  
**[3:29:57]** description of test description and  
**[3:30:00]** apparently when I click on copy it's  
**[3:30:02]** going to copy that to my clipboard so  
**[3:30:04]** let's see if that is true so I'm going  
**[3:30:05]** to click copy it says API route copy to  
**[3:30:08]** the clipboard and if I paste there we go  
**[3:30:10]** you can see that I pasted test  
**[3:30:11]** description so whatever I passed in the  
**[3:30:13]** description prop was copied to my  
**[3:30:15]** clipboard  
**[3:30:16]** great and now let's go ahead and  
**[3:30:17]** actually write a proper title so the  
**[3:30:19]** title here uh I want to help the user by  
**[3:30:22]** showing them what environment variable  
**[3:30:24]** should be named for this store when they  
**[3:30:26]** connect to their front end so I'm going  
**[3:30:28]** to write nextore public _ API uncore URL  
**[3:30:33]** now you don't have to name it exactly  
**[3:30:35]** like this next public is important uh  
**[3:30:39]** but what I'm trying to say is whatever  
**[3:30:41]** you put here won't matter for this  
**[3:30:43]** project so I'm just helping you to  
**[3:30:44]** create a good dashboard so it connects  
**[3:30:47]** well to any other front end so that's  
**[3:30:49]** why I'm kind of doing this this  
**[3:30:51]** component won't be function won't  
**[3:30:54]** improve the functionality of this  
**[3:30:55]** project but it is a cool feature to have  
**[3:30:57]** and we are building a very complex  
**[3:30:59]** dashboard so we are backing it with a  
**[3:31:01]** lot of features such as stuff like this  
**[3:31:04]** uh great and before I fill my  
**[3:31:06]** description uh I want to go ahead and  
**[3:31:09]** add uh another hook here so let's go  
**[3:31:12]** ahead I'm going to close everything I'm  
**[3:31:13]** going to into my Hooks and I'm going to  
**[3:31:15]** create a new file use- origin. TSX so  
**[3:31:18]** I'm going to create a hook where I can  
**[3:31:19]** safely access the window object in next3  
**[3:31:22]** so that's a little bit tricky because uh  
**[3:31:25]** you know that a lot of stuff in xer is  
**[3:31:26]** serers side rendering and on the server  
**[3:31:28]** the window object does not exist that's  
**[3:31:30]** only available in the browser so let's  
**[3:31:32]** go ahead and write export const use  
**[3:31:35]** origin it's going to be an arrow  
**[3:31:37]** function and let's write const mounted  
**[3:31:40]** set mounted use state is going to be  
**[3:31:43]** false and let's just import use state uh  
**[3:31:46]** from react so I'm going to do that at  
**[3:31:48]** the top so import uh use state from  
**[3:31:51]** react like that and let's also  
**[3:31:53]** immediately add use effect perfect now  
**[3:31:57]** that we have that uh let's actually get  
**[3:32:00]** our origin so we're going to do a long  
**[3:32:02]** line which is going to do kind of full  
**[3:32:04]** backs for the origin so  
**[3:32:06]** const origin is equal to type of window  
**[3:32:11]** is not undefined so if window is not  
**[3:32:14]** undefined and and if we have a  
**[3:32:18]** window.location do origin in that case  
**[3:32:22]** we are going to use window. location.  
**[3:32:26]** origin because it's available  
**[3:32:28]** otherwise we're going to use an empty  
**[3:32:31]** string so it's a long line but what  
**[3:32:34]** we're doing is we're checking if the  
**[3:32:36]** window is available if it is we are  
**[3:32:38]** checking if window. location exists if  
**[3:32:40]** that's true we are using window  
**[3:32:42]** location. origin otherwise we are  
**[3:32:45]** passing an empty the string perfect and  
**[3:32:47]** now that we have this let's go ahead and  
**[3:32:49]** write use  
**[3:32:52]** effect set mounted to true so this is  
**[3:32:55]** the hydration trick that I already did a  
**[3:32:57]** few times if we are mounted just return  
**[3:33:02]** empty otherwise return origin like this  
**[3:33:06]** perfect now you can go back in the app  
**[3:33:09]** folder dashboard routes settings  
**[3:33:12]** components settings form right here and  
**[3:33:15]** you can go ahead and modify the  
**[3:33:17]** description now so I'm going to open  
**[3:33:19]** curly brackets and I'm going to add back  
**[3:33:21]** tick I'm going to use the origin so I  
**[3:33:25]** actually forgot to use the hook and we  
**[3:33:27]** are using the window object but I'm  
**[3:33:29]** going to fix that later and I'm going to  
**[3:33:30]** write slash API slash and I'm going to  
**[3:33:33]** use ps. store ID like this and you can  
**[3:33:36]** see how that generated the correct URL  
**[3:33:39]** to access my store so later on when we  
**[3:33:43]** get to our front end store uh we are  
**[3:33:46]** going to just copy this we're going to  
**[3:33:48]** paste it in our code and our entire  
**[3:33:51]** store will be connected to this API  
**[3:33:53]** which is later going to be even more  
**[3:33:55]** advanced than just a couple of um just a  
**[3:33:59]** couple of routes uh great so that's it  
**[3:34:02]** the reason I wanted you to create this  
**[3:34:04]** in the settings I know it doesn't kind  
**[3:34:05]** of make sense so I just told you okay  
**[3:34:07]** we're going to create settings and some  
**[3:34:09]** routes and all of a sudden we're  
**[3:34:10]** building this component that's because  
**[3:34:12]** every single form uh that we're going to  
**[3:34:14]** create from now on is going to have this  
**[3:34:16]** component and we just saved ourselves a  
**[3:34:18]** lot of time because now it's finished  
**[3:34:20]** and we can just reuse it throughout uh  
**[3:34:22]** the project perfect and one last thing I  
**[3:34:25]** want to do is I want to go in the alert  
**[3:34:28]** uh API alert which we just  
**[3:34:30]** created and I just want to mark it as  
**[3:34:32]** use  
**[3:34:33]** client so the reason it's working right  
**[3:34:36]** now is because the only place we are  
**[3:34:37]** using the API alert component is in the  
**[3:34:40]** settings form which is a client  
**[3:34:42]** component but if we were to add it in a  
**[3:34:44]** server component we without explicitly  
**[3:34:46]** mentioning use client at the top it  
**[3:34:48]** would have bro broken the app so this  
**[3:34:50]** way we just ensured that does not happen  
**[3:34:53]** good good job great job you did a lot of  
**[3:34:56]** useful things and a lot of things we can  
**[3:34:58]** reuse in the future forms to speed up  
**[3:35:00]** this  
**[3:35:01]** process so I made a mistake in my  
**[3:35:05]** settings form right here so I used  
**[3:35:09]** origin right here but what I forgot was  
**[3:35:11]** to actually use the hook use origin you  
**[3:35:14]** might have noticed that  
**[3:35:16]** uh so why is this working well because  
**[3:35:17]** this is referring to  
**[3:35:20]** window. origin or window.location that  
**[3:35:23]** origin but you don't have to type those  
**[3:35:25]** because they are Global but this can  
**[3:35:28]** cause hydration errors regardless of the  
**[3:35:30]** fact that it's working so I just want to  
**[3:35:32]** ensure that we are doing this the proper  
**[3:35:34]** way so I'm going to write const origin  
**[3:35:37]** is equal to use origin like this and you  
**[3:35:40]** can import use origin from uh hooks use  
**[3:35:44]** origin like that and then you're going  
**[3:35:46]** to use that origin and now that you can  
**[3:35:49]** see how when I refresh for a second  
**[3:35:51]** there is nothing in the origin so this  
**[3:35:53]** ensures that during that Split Second in  
**[3:35:55]** the serers side rendering uh we're not  
**[3:35:57]** going to get a hydration error uh great  
**[3:36:00]** so what we'll focus on building now is  
**[3:36:03]** the second entity in our database which  
**[3:36:05]** is going to be uh the Billboards so  
**[3:36:08]** let's go ahead let's close everything  
**[3:36:11]** here and I'm going to go in my schema  
**[3:36:13]** Prisma so I'm going to go in Prisma SCH  
**[3:36:15]** . Prisma right here and one thing I want  
**[3:36:18]** to mention if you're not seeing these  
**[3:36:20]** colors so my generator client is blue my  
**[3:36:23]** strings are yellow and my variables are  
**[3:36:26]** white my brackets are uh what is this  
**[3:36:29]** red or pink uh if you're not seeing this  
**[3:36:31]** it means you don't have the extension  
**[3:36:33]** for Prisma so just go in your extensions  
**[3:36:36]** type Prisma and install the first  
**[3:36:38]** package right here so I just wanted to  
**[3:36:40]** give you that little tip great so we  
**[3:36:42]** have to create a model for our billboard  
**[3:36:46]** let's go ahead and do that so model  
**[3:36:49]** billboard is going to have an ID which  
**[3:36:52]** is a type of a  
**[3:36:54]** string ID and default is going to be uu  
**[3:36:58]** ID like this next is going to have a  
**[3:37:01]** relation to the store so Billboards can  
**[3:37:04]** only exist inside a specific store so  
**[3:37:07]** let's go ahead and write store ID that's  
**[3:37:09]** going to be a type of string and we're  
**[3:37:11]** also going to have store and that is  
**[3:37:13]** going to be the store object sorry the  
**[3:37:17]** store model and it's going to have a  
**[3:37:19]** relation which is going to be called  
**[3:37:21]** store to billboard like that it's going  
**[3:37:24]** to have Fields so I'm just going to  
**[3:37:26]** expand my code so you can see everything  
**[3:37:27]** that I'm writing so fields are going to  
**[3:37:30]** be store ID and references are going to  
**[3:37:33]** be ID like that and now we have an error  
**[3:37:36]** because we have defined a relation here  
**[3:37:38]** but we have not defined it in the store  
**[3:37:40]** model right here so just below this user  
**[3:37:42]** ID go ahead and add billboards  
**[3:37:45]** like this and add a billboard like this  
**[3:37:48]** and add an array at the end and add a  
**[3:37:50]** relation here as well and call it store  
**[3:37:53]** to billboard as well great now the error  
**[3:37:56]** is gone but we still have a warning  
**[3:37:59]** which we're going to fix with an index  
**[3:38:00]** decorator later great so we have that  
**[3:38:03]** now so let me explain just a little bit  
**[3:38:05]** here so we have added a store property  
**[3:38:09]** to this billboard actually we have added  
**[3:38:11]** the store ID property and we defined a  
**[3:38:14]** relation here so that relation is uh a  
**[3:38:17]** connected relation to this store it's  
**[3:38:19]** named the same uh and it's targeting the  
**[3:38:22]** field store ID and it's referring to the  
**[3:38:26]** ID in the store so that's what these  
**[3:38:29]** references and Fields mean great besides  
**[3:38:32]** this billboard is also going to have a  
**[3:38:34]** label which is also a type of string and  
**[3:38:37]** it's going to have image URL so a single  
**[3:38:40]** image which is also going to be a string  
**[3:38:43]** uh and it's also going to have created  
**[3:38:44]** ad which is a date time and default of  
**[3:38:48]** that is going to be now and it's going  
**[3:38:50]** to have updated at which is also date  
**[3:38:52]** time and that is a type of at updated at  
**[3:38:56]** like this uh actually we did not execute  
**[3:38:59]** this my apologies so the same as this  
**[3:39:01]** and the same as this perfect and now  
**[3:39:03]** let's just fix fix this warning so you  
**[3:39:06]** can Google how to fix this I found this  
**[3:39:08]** solution so store ID and that resolves  
**[3:39:11]** that error great so what do we do now  
**[3:39:14]** that we added a billboard because right  
**[3:39:16]** now if you try let's go ahead let's go  
**[3:39:18]** into uh this layout right here or let's  
**[3:39:21]** go somewhere where we have Prisma I  
**[3:39:23]** think that's root right here so we have  
**[3:39:25]** Prisma here let's just try and write  
**[3:39:27]** const billboard to be a wait Prisma db.  
**[3:39:31]** billboard and what happens billboard  
**[3:39:33]** doesn't exist on property Prisma that is  
**[3:39:36]** because we have not run npx Prisma  
**[3:39:39]** generate on this billboard right here so  
**[3:39:41]** let's go ahead and let's go in our  
**[3:39:43]** terminal I'm going to shut down the  
**[3:39:45]** appli and I highly suggest you do the  
**[3:39:47]** same every time you make uh changes to  
**[3:39:49]** the Prisma so what we have to do first  
**[3:39:51]** is npx Prisma  
**[3:39:54]** generate and now you can see that if I  
**[3:39:56]** go in my layout there we go it's no  
**[3:39:58]** longer an error and it autocompletes to  
**[3:40:00]** the billboard perfect see you can now  
**[3:40:02]** remove that we don't need it so no  
**[3:40:04]** changes needed to the root uh great so  
**[3:40:07]** go back in schema. Prisma right here and  
**[3:40:10]** the next thing we have to do is we have  
**[3:40:11]** to push this to the planet scale so go  
**[3:40:14]** ahead and run NPS X Prisma DB push and  
**[3:40:18]** let's see what happens  
**[3:40:20]** now so after a couple of seconds there  
**[3:40:23]** we go your database is now in sync with  
**[3:40:25]** your schema Prisma perfect and now you  
**[3:40:28]** can mpm run Dev again and just refresh  
**[3:40:31]** your page to confirm everything is  
**[3:40:33]** working as it should uh great now that  
**[3:40:36]** we have that  
**[3:40:38]** working uh what we are going to focus on  
**[3:40:41]** is creating the uh navigation for the  
**[3:40:44]** billboard so let's go into app sorry  
**[3:40:46]** let's go into components main nav right  
**[3:40:48]** here and you can just go ahead and copy  
**[3:40:50]** this actually maybe better copy the  
**[3:40:52]** settings and just above the settings add  
**[3:40:55]** this and replace this routes with  
**[3:40:58]** billboard like that uh sorry Billboards  
**[3:41:01]** like this so it's uh it's multiple and  
**[3:41:05]** the label is going to be Billboards as  
**[3:41:07]** well and there we go now we have the  
**[3:41:08]** Billboards and if I click here I'm going  
**[3:41:10]** to get a 404 because this page does not  
**[3:41:13]** uh exist so let's go ahead and and let's  
**[3:41:15]** actually build this page so I'm going to  
**[3:41:17]** go in the app folder dashboard store ID  
**[3:41:21]** routes and the same way I did with  
**[3:41:22]** settings I'm going to create a new  
**[3:41:23]** folder called Billboards like that and  
**[3:41:26]** inside uh inside I'm going to create a  
**[3:41:29]** new page. TSX like this I'm going to  
**[3:41:32]** call it Billboards page I'm going to  
**[3:41:35]** return a div which says  
**[3:41:37]** Billboards like that and once I refresh  
**[3:41:40]** there we go now it's fixed it says  
**[3:41:42]** Billboards so this is my structure  
**[3:41:44]** inside the group dashboard folder inside  
**[3:41:46]** the store ID inside the group routes I  
**[3:41:49]** have a billboard folder in the same  
**[3:41:51]** level as my settings and inside I have a  
**[3:41:54]** page. TSX uh perfect so what I want to  
**[3:41:58]** do now is I'm just going to style this a  
**[3:42:00]** little bit so class name is going to be  
**[3:42:04]** flex-all like this inside I'm going to  
**[3:42:06]** add another class name like this this is  
**[3:42:09]** going to be Flex D1 space- y-4 p-8 and  
**[3:42:14]** pt- six like this great uh and inside  
**[3:42:19]** I'm going to add another component  
**[3:42:21]** called billboard client like this and  
**[3:42:26]** I'm going to go ahead and create a  
**[3:42:27]** components folder inside of this  
**[3:42:29]** Billboards folder components and I'm  
**[3:42:32]** going to go ahead and create a new file  
**[3:42:33]** client. DSX and this is you guessed it  
**[3:42:36]** going to be a client component where we  
**[3:42:38]** are going to load all of our Billboards  
**[3:42:40]** for now we have no Billboards so we  
**[3:42:42]** won't be building that whole component  
**[3:42:44]** with no data but we are going to prepare  
**[3:42:47]** uh a couple of stuff  
**[3:42:49]** inside so let's go ahead and Mark this  
**[3:42:52]** as use client and let's just write  
**[3:42:55]** export con billboard client like that  
**[3:42:59]** and for now you can just return a  
**[3:43:01]** fragment like this let's go ahead and  
**[3:43:04]** create a div here class name of flex  
**[3:43:08]** items denter justify Dash  
**[3:43:11]** between and just say  
**[3:43:13]** billboard client like that and then you  
**[3:43:17]** can go back in your page. TSX file and  
**[3:43:20]** import this uh  
**[3:43:22]** from your components so import destruct  
**[3:43:25]** billboard client from do/ components  
**[3:43:29]** client like that and there we go now it  
**[3:43:31]** says billboard client right here perfect  
**[3:43:34]** and in this client I just want to add a  
**[3:43:35]** heading which is a component we already  
**[3:43:37]** have so heading you can import that from  
**[3:43:39]** at/ components uh UI heading like this  
**[3:43:43]** uh let's go ahead and give the title of  
**[3:43:46]** billboards and I'm going to add  
**[3:43:49]** hardcoded zero for now this is of course  
**[3:43:51]** later going to be uh it's going to be  
**[3:43:54]** dynamic and description is going to be  
**[3:43:58]** manage uh Billboards for your store like  
**[3:44:03]** this uh great and now just below this  
**[3:44:05]** heading I'm going to add a button  
**[3:44:07]** element which you can add from add/  
**[3:44:09]** components UI button and we're going to  
**[3:44:11]** add a plus icon inside I'm going to give  
**[3:44:14]** this a class name of uh margin right 2  
**[3:44:18]** h-4 and  
**[3:44:20]** W-4 like this and it's going to say add  
**[3:44:23]** new like this there we go for now that's  
**[3:44:26]** all we're going to do in this billboard  
**[3:44:28]** client component uh and we can already  
**[3:44:30]** prepare the separator so go ahead and  
**[3:44:32]** add the separator from add/ components  
**[3:44:36]** UI separator like this great so this is  
**[3:44:39]** ready now uh what we're going to add  
**[3:44:41]** here later is a big data table uh but  
**[3:44:44]** for now uh we have nothing to iterate  
**[3:44:47]** over so really no need to build the  
**[3:44:49]** whole component if there is no data for  
**[3:44:51]** us to look at so instead we are first  
**[3:44:54]** going to focus on creating the form to  
**[3:44:56]** create new Billboards so I'm going to go  
**[3:44:59]** ahead and add a router to this client so  
**[3:45:02]** const router is equal use router from  
**[3:45:04]** next SL navigation and let's also get  
**[3:45:06]** the params so con params is equal use  
**[3:45:08]** params from next SL navigation like this  
**[3:45:11]** perfect and now that we have those and  
**[3:45:13]** I'm just going to move them to the top  
**[3:45:15]** I'm going to go ahead and add an on  
**[3:45:17]** click  
**[3:45:18]** function uh to this button right here  
**[3:45:20]** which is going to say router. push I'm  
**[3:45:23]** going to open backck and I'm going to  
**[3:45:26]** slash par. store  
**[3:45:29]** ID slash Billboards Slash new like this  
**[3:45:35]** so once I click you can see I'm uh I go  
**[3:45:38]** to 44 because we have not created this  
**[3:45:41]** Slash new route but the trick is this  
**[3:45:45]** route right here slash Billboards SL new  
**[3:45:48]** won't be hardcoded to new in fact we're  
**[3:45:51]** going to create a new folder inside of  
**[3:45:53]** this Billboards folder we're going to  
**[3:45:54]** create a new folder called billboard ID  
**[3:45:58]** like this so go ahead inside and create  
**[3:46:01]** a new page. TSX and I'm just going to go  
**[3:46:05]** and quickly write uh billboard page like  
**[3:46:09]** this so a single billboard and inside  
**[3:46:11]** I'm just going to say uh this is a form  
**[3:46:14]** for  
**[3:46:16]** Billboards like that and once I refresh  
**[3:46:18]** here there we go now it works so yes I  
**[3:46:21]** can write Slash new or slash1 2 3 1 2 3  
**[3:46:24]** and this is still going to work so you  
**[3:46:26]** can see how we are going to use this uh  
**[3:46:28]** here I purposely redirect to Slash new  
**[3:46:31]** and you're going to see why in a reason  
**[3:46:34]** in a minute so inside this uh page. TSX  
**[3:46:37]** right here what I'm going to do is first  
**[3:46:39]** I'm going to mark this as an  
**[3:46:40]** asynchronous function right here and I'm  
**[3:46:43]** going to go ahead and extract the params  
**[3:46:46]** from here because it's a server  
**[3:46:47]** component so this is how I can get them  
**[3:46:49]** and let's also give here a uh type so  
**[3:46:52]** billboard ID is a type of string how do  
**[3:46:55]** I know that in my params I'm going to  
**[3:46:57]** get a billboard ID because I have that  
**[3:46:59]** in this folder right here perfect and  
**[3:47:02]** now what I'm going to do is I'm going to  
**[3:47:04]** attempt to fetch an existing billboard  
**[3:47:07]** using the ID in our URL so const  
**[3:47:10]** billboard is going to be await Prisma DB  
**[3:47:13]** which you can import from at/ La Prisma  
**[3:47:15]** db. billboard. find  
**[3:47:19]** unique where ID is equal to perm.  
**[3:47:23]** billboard ID like this perfect and we  
**[3:47:27]** actually don't care if this billboard  
**[3:47:29]** exists or not so let's see I'm going to  
**[3:47:32]** write existing billboard is going to  
**[3:47:36]** be billboard do label like this and  
**[3:47:42]** there we go it says nothing and that's  
**[3:47:44]** correct because in my URL I am at Slash  
**[3:47:47]** new and we are going to use this we're  
**[3:47:49]** going to use the fact whether billboard  
**[3:47:52]** is found or not in the database to know  
**[3:47:54]** whether to display a new form or an edit  
**[3:47:58]** form so this is how we going to decide  
**[3:48:00]** whether the user wants to edit an  
**[3:48:02]** existing billboard or create a new  
**[3:48:03]** billboard so that's why we redirect to  
**[3:48:06]** Slash new because that is technically  
**[3:48:08]** mapped to this billboard ID and then  
**[3:48:11]** this ID is Tech it's searching for this  
**[3:48:14]** technically which obviously is not going  
**[3:48:16]** to be found meaning that yes we are  
**[3:48:18]** going to use that fact that nothing was  
**[3:48:20]** found to turn on uh a specific form  
**[3:48:24]** which is going to trigger the creation  
**[3:48:26]** of a new billboard rather than updating  
**[3:48:28]** an existing one but in other cases if  
**[3:48:31]** the billboard ID in the URL is correct  
**[3:48:34]** we're just going to use that as initial  
**[3:48:36]** data like we did in the settings and  
**[3:48:38]** then we're going to uh trigger an option  
**[3:48:41]** to update rather than to create a new  
**[3:48:43]** one great so let's go ahead and modify  
**[3:48:46]** this a little bit so I'm going to oops  
**[3:48:48]** I'm going to create a div here again  
**[3:48:50]** with the class name of flex Das call I'm  
**[3:48:54]** going to open a new div with the class  
**[3:48:56]** name of flex -1 space- y-4 p-8 and  
**[3:49:03]** pt-6 like this uh great and what I'm  
**[3:49:06]** going to actually do now uh is I'm going  
**[3:49:10]** to copy the settings form so let's go  
**[3:49:14]** into settings let's go into components  
**[3:49:16]** settings form and go back into your  
**[3:49:19]** billboard ID right here create a new  
**[3:49:21]** folder called components and just paste  
**[3:49:24]** it here and we are going to rename this  
**[3:49:26]** to billboard form like that great so  
**[3:49:31]** let's go ahead and while we are in this  
**[3:49:33]** billboard form let's just rename all the  
**[3:49:36]** instances of setting form so I have the  
**[3:49:38]** setting form props I have the setting  
**[3:49:40]** form values I have the setting form  
**[3:49:43]** setting form props again setting form  
**[3:49:45]** values again and setting form values  
**[3:49:47]** again here and I'm going to rename this  
**[3:49:49]** to billboard form like this so now you  
**[3:49:52]** can see that all of my instances are in  
**[3:49:54]** billboard form perfect and now I can go  
**[3:49:58]** in my page. TSX in my billboard ID and I  
**[3:50:01]** can add that billboard form right here  
**[3:50:05]** and I can import it from do/ components  
**[3:50:07]** billboard form because we are referring  
**[3:50:09]** to this components right here and we  
**[3:50:11]** have an error here because it expects  
**[3:50:13]** initial data but we have not passed it  
**[3:50:15]** so let's go ahead and say initial data  
**[3:50:17]** is equal to billboard and we are still  
**[3:50:20]** going to get an error because remember  
**[3:50:21]** we copied this from server settings so  
**[3:50:25]** our server set sorry our store settings  
**[3:50:27]** so our store settings is expecting store  
**[3:50:30]** to be initial data but that is not going  
**[3:50:32]** to be the case here so let's change the  
**[3:50:35]** billboard form props to for initial data  
**[3:50:37]** instead of store is going to take a  
**[3:50:41]** billboard or it's going to take null  
**[3:50:44]** because there is a a chance that uh the  
**[3:50:46]** billboard was not found and let's also  
**[3:50:48]** just import the billboard in place of  
**[3:50:51]** store from Prisma SL client like this  
**[3:50:54]** there we go now let's go ahead uh and  
**[3:50:57]** let's see uh what happens here so I  
**[3:51:01]** still have an error here so let me just  
**[3:51:03]** check why that is happening I assume  
**[3:51:05]** it's because initial date is not the  
**[3:51:07]** proper name it's initial data like this  
**[3:51:10]** there we go so now the error has gone  
**[3:51:12]** away perfect but of course we have some  
**[3:51:15]** other uh errors now so let me just go  
**[3:51:17]** ahead and just I just want to reorder a  
**[3:51:20]** couple of things so I'm going to move  
**[3:51:21]** this form schema above my interface I  
**[3:51:24]** just feel uh better with it uh that way  
**[3:51:27]** uh great and I want to move this right  
**[3:51:31]** here at the bottom great like that  
**[3:51:34]** perfect so now that we have that uh  
**[3:51:36]** let's go ahead and first let's remove um  
**[3:51:40]** let's fix this default values first  
**[3:51:42]** great so we have the initial data right  
**[3:51:44]** but we have an error because there's a  
**[3:51:46]** possibility that it's null as I defined  
**[3:51:49]** right here so in order to fix this I'm  
**[3:51:51]** going to add a type pipe right here and  
**[3:51:53]** I'm going to manually add the label to  
**[3:51:56]** be empty and I'm going to add image URL  
**[3:51:59]** to be empty as well but we still have  
**[3:52:01]** the errors because we're using Zod and  
**[3:52:03]** our Zod has some different fields  
**[3:52:05]** defined right here so let's go ahead and  
**[3:52:07]** fix that instead of the name is going to  
**[3:52:09]** be label because that's what we just  
**[3:52:10]** named in our schema Prisma right here in  
**[3:52:13]** Prisma schema you can see that we have a  
**[3:52:16]** label not a name right so we have the  
**[3:52:18]** label and we also have the image  
**[3:52:22]** URL like this so add z. string for that  
**[3:52:25]** to I'll say a main one like that and  
**[3:52:28]** there we go now our errors for the  
**[3:52:31]** default values uh officially went away  
**[3:52:34]** great now obviously we're going to have  
**[3:52:36]** to modify our onsubmit and our on delete  
**[3:52:39]** as well you can see that the API is  
**[3:52:40]** still pointing at the stores but we're  
**[3:52:42]** going to do that uh when we get to that  
**[3:52:45]** so for now change this settings so we're  
**[3:52:47]** going to go and modify this title so it  
**[3:52:49]** actually uh looks the way it should and  
**[3:52:52]** we're not going to hardcode it here uh  
**[3:52:54]** instead we're going to go ahead and  
**[3:52:56]** we're going to go just above our form  
**[3:52:58]** right here and create cons title it's  
**[3:53:01]** going to check if there is initial data  
**[3:53:03]** if it is it's going to say edit  
**[3:53:06]** billboard otherwise it's going to say  
**[3:53:09]** create billboard and you can copy this  
**[3:53:13]** and now we're going to use the  
**[3:53:14]** description  
**[3:53:15]** so if there is uh initial data instead  
**[3:53:18]** of edit billboard we're actually going  
**[3:53:21]** to write edit the billboard otherwise  
**[3:53:22]** it's going to be add a new billboard now  
**[3:53:26]** we're also going to have a tost message  
**[3:53:28]** in that case we're going to say  
**[3:53:29]** billboard  
**[3:53:32]** updated otherwise we're going to write  
**[3:53:35]** uh billboard created like that and I  
**[3:53:38]** like to use a dot in my messages and  
**[3:53:41]** last we have the action so if there is  
**[3:53:43]** initial data in that case we're going to  
**[3:53:45]** say save  
**[3:53:47]** changes otherwise we're going to say  
**[3:53:50]** create like this so let's go into our  
**[3:53:52]** heading right now uh where is it right  
**[3:53:55]** here and let's change this settings  
**[3:53:56]** title to title like this great now it  
**[3:53:59]** says create billboard right here and for  
**[3:54:01]** description let's change this to  
**[3:54:05]** description right here perfect and now  
**[3:54:07]** let's go ahead let's find our button  
**[3:54:10]** where it says save changes and let's  
**[3:54:12]** change this to action like this great  
**[3:54:14]** and now it's changed to create perfect  
**[3:54:17]** and for now we can remove this API alert  
**[3:54:19]** because we're going to do something  
**[3:54:21]** different here uh perfect now we have to  
**[3:54:24]** add the proper fields for this uh for  
**[3:54:28]** this uh well entity because it doesn't  
**[3:54:30]** have the name field instead it has uh a  
**[3:54:33]** label field so let's go ahead uh and  
**[3:54:36]** change this by adding the label like  
**[3:54:39]** this so label and there we go the error  
**[3:54:41]** went away and rename the form label uh  
**[3:54:43]** as well  
**[3:54:44]** and instead of store name here we're  
**[3:54:46]** going to write  
**[3:54:47]** billboard label like this there we go so  
**[3:54:51]** now it says label billboard label create  
**[3:54:53]** a new billboard and create a billboard  
**[3:54:55]** and you can see how it's very similar to  
**[3:54:56]** settings but we access it through here  
**[3:54:59]** perfect and one thing that looks weird  
**[3:55:01]** is that we have a delete button in a  
**[3:55:03]** form to create a new billboard so let's  
**[3:55:06]** go ahead uh and let's add some checks  
**[3:55:08]** which are going to hide that so go ahead  
**[3:55:10]** and find this button and we're just  
**[3:55:12]** going to wrap it uh inside a conditional  
**[3:55:14]** which is going to check if there is  
**[3:55:15]** initial data in that case and that case  
**[3:55:18]** only you're going to render this button  
**[3:55:21]** like  
**[3:55:22]** this there we go so now it's gone so  
**[3:55:25]** only after we successfully create a  
**[3:55:27]** billboard with a label are we going to  
**[3:55:29]** be able uh to actually show that delete  
**[3:55:32]** button uh perfect so before we actually  
**[3:55:36]** do anything that is able to create the  
**[3:55:38]** button uh and before we modify all of  
**[3:55:40]** this messages right here and all of this  
**[3:55:43]** wrong API routes for now what we are  
**[3:55:46]** going to do is we have to create another  
**[3:55:48]** component we have to create a component  
**[3:55:50]** for image upload in order to do that we  
**[3:55:53]** first have to set up our cloudinary  
**[3:55:55]** account so go into Google or use my link  
**[3:55:57]** in the description and find the  
**[3:55:59]** cloudinary website and from here go  
**[3:56:02]** ahead and either click sign up for free  
**[3:56:04]** or log in so I'm just going to do that  
**[3:56:06]** real quick great and after you've  
**[3:56:09]** successfully logged in you're going to  
**[3:56:11]** be seeing something similar to this  
**[3:56:13]** perhaps you will see this dashboard  
**[3:56:15]** screen and this is where I want you to  
**[3:56:16]** stay I want you to stay on this screen  
**[3:56:18]** which has your Cloud name right here so  
**[3:56:21]** you can easily copy that because we're  
**[3:56:23]** going to need it now so what we need  
**[3:56:25]** besides the cloudinary is the next-  
**[3:56:28]** cloudinary npm package so you can also  
**[3:56:31]** use the link in the description or  
**[3:56:32]** Google next- cloudinary and go ahead and  
**[3:56:35]** select installation right here and we're  
**[3:56:37]** going to use npm install next- Cloud  
**[3:56:40]** inary so let's go ahead and I'm going to  
**[3:56:42]** open my terminal and sh shut down my  
**[3:56:45]** application and I'm going to write mpm  
**[3:56:47]** install next- cloudinary and I'm going  
**[3:56:50]** to press enter wait a couple of seconds  
**[3:56:52]** for this to install and then we're going  
**[3:56:54]** to go onto step two right here uh which  
**[3:56:56]** is  
**[3:56:57]** configuration great so I'm going to go  
**[3:56:59]** ahead and run my project again I'm going  
**[3:57:03]** to go ahead and I'm going to find my  
**[3:57:05]** environment file right here and I'm  
**[3:57:08]** going to copy the next public Cloud  
**[3:57:10]** iname so you can just go ahead uh and  
**[3:57:12]** copy this and I'm going to paste it at  
**[3:57:15]** the bottom here so there we go next  
**[3:57:17]** public cloud in rename and we have to  
**[3:57:19]** replace this your Cloud name with our  
**[3:57:22]** dashboard Cloud name right here so just  
**[3:57:24]** click copy here and paste that in here  
**[3:57:27]** perfect and now we ready to create our  
**[3:57:30]** image upload component so let's go ahead  
**[3:57:33]** uh and let's do that I'm going to close  
**[3:57:35]** everything here I'm going to go into my  
**[3:57:37]** components into my UI and I'm going to  
**[3:57:39]** create a new file called image- upload.  
**[3:57:42]** vsx great so let let's go ahead and  
**[3:57:44]** write con image upload like this and I'm  
**[3:57:48]** just going to quickly  
**[3:57:49]** return image upload like that uh perfect  
**[3:57:54]** and now let's slowly uh modify this to  
**[3:57:57]** actually connect to cloud inary and for  
**[3:57:59]** us to be able to upload images so I'm  
**[3:58:01]** going to write use client at the top  
**[3:58:03]** right here uh and let's go ahead and  
**[3:58:05]** create an interface so interface image  
**[3:58:07]** upload props disabled is going to be an  
**[3:58:11]** optional Boolean on change he's going to  
**[3:58:14]** take a value which is a string and he's  
**[3:58:16]** going to return it on remove same thing  
**[3:58:21]** string and void so this is going to be  
**[3:58:24]** both a component uh to upload an image  
**[3:58:26]** and a component to display those  
**[3:58:28]** uploaded images and we're going to have  
**[3:58:30]** a value which is an array of strings so  
**[3:58:32]** it can display multiple images at once  
**[3:58:35]** great so we have this image upload right  
**[3:58:37]** now and let's assign this to react. FC  
**[3:58:40]** image upload props like that and let's  
**[3:58:43]** extract all of those so disabled uh on  
**[3:58:46]** change on  
**[3:58:48]** remove and value like this perfect and  
**[3:58:52]** now let's do the good old trick for  
**[3:58:55]** mounting so if you want you can go into  
**[3:58:57]** your providers model provider and just  
**[3:59:00]** copy this is Mount set is mounted use  
**[3:59:03]** effect and is mounted and paste it here  
**[3:59:05]** and just add the use State uh and use  
**[3:59:09]** effect from react so to do that uh you  
**[3:59:11]** can just import use  
**[3:59:14]** and use effect from react like this and  
**[3:59:18]** there we go and this just ensures that  
**[3:59:20]** we have no problem with hydration  
**[3:59:22]** regarding this component great and let's  
**[3:59:25]** export default image upload so we don't  
**[3:59:28]** forget to do that later great and now  
**[3:59:31]** that we have that uh let's go ahead and  
**[3:59:33]** let's write our onchain on upload  
**[3:59:35]** function so const on upload is going to  
**[3:59:38]** take the result which is a type of any  
**[3:59:40]** because Cloud inary doesn't have the  
**[3:59:42]** typings uh and we're going to call on  
**[3:59:44]** change and the result is going to be uh  
**[3:59:48]** result. info.  
**[3:59:51]** securecore URL like this so result.  
**[3:59:55]** info. securecore URL the way I found  
**[3:59:58]** this out the way I know this is not  
**[4:00:00]** really from the documentation but I  
**[4:00:02]** conso log the result that I got after my  
**[4:00:04]** image has been uploaded using this next  
**[4:00:07]** uh cloudinary component and I figured  
**[4:00:09]** out okay it's this exact thing that I  
**[4:00:12]** need perfect so now that we have this uh  
**[4:00:16]** oh yeah and we also let's just move this  
**[4:00:19]** right here so I don't want to break uh  
**[4:00:21]** this before that great so make sure your  
**[4:00:24]** is mounted is below on upload like that  
**[4:00:28]** and now let's go ahead uh and let's  
**[4:00:30]** actually uh create this vidget so inside  
**[4:00:34]** of this div create a new div with a  
**[4:00:36]** class name mb-4 Flex items D Center and  
**[4:00:41]** GAP D4 so we are preparing uh our  
**[4:00:44]** positioning for the images so now I'm  
**[4:00:46]** going to go ahead and iterate over the  
**[4:00:49]** value so our value is an array of  
**[4:00:51]** strings meaning it's an array of image  
**[4:00:54]** URLs so I'm going to write  
**[4:00:57]** map URL like this and I'm going to go  
**[4:01:01]** ahead uh and show you uh how to render  
**[4:01:05]** uh how to continue so go ahead and write  
**[4:01:07]** a div like this and let's give it a key  
**[4:01:10]** which is going to be the URL like this  
**[4:01:12]** and before I continue I'm just going to  
**[4:01:14]** show you what we are going to build so  
**[4:01:16]** you're not  
**[4:01:17]** confused so we are going to be building  
**[4:01:20]** this component right here right we'll be  
**[4:01:22]** able to click upload image and we'll be  
**[4:01:24]** able to select a billboard and we'll be  
**[4:01:27]** able to preview it right here so that's  
**[4:01:30]** what we're building right now this  
**[4:01:32]** value. map is going to be an iteration  
**[4:01:34]** of these images so that's what we going  
**[4:01:36]** to add here in a form great so I'm going  
**[4:01:39]** to close this and continue working here  
**[4:01:41]** uh great so we gave this a key now let's  
**[4:01:44]** go ahead and give this a class name of  
**[4:01:47]** relative  
**[4:01:49]** w-200 pixels in square brackets like  
**[4:01:52]** that uh  
**[4:01:54]** h- 200 pixels in square brackets as well  
**[4:01:57]** around it- MD and overflow Das hidden  
**[4:02:00]** like that and I'm going to expand this  
**[4:02:03]** so you can see better great now inside  
**[4:02:05]** I'm going to open another div with the  
**[4:02:07]** class name of  
**[4:02:10]** z-10 absolute top-2 and wr-2 this is  
**[4:02:14]** going to be a container for our delete  
**[4:02:15]** button of individual images I'm going to  
**[4:02:18]** add that button from do/ button and as  
**[4:02:21]** you already know I'm going to replace  
**[4:02:23]** that with components slui like this and  
**[4:02:25]** I'm going to separate the Imports  
**[4:02:28]** perfect and I'm going to add the trash  
**[4:02:29]** icon from Lucid react and I'm going to  
**[4:02:32]** move that to the top it's a self-closing  
**[4:02:35]** tag and let's go ahead and give it the  
**[4:02:37]** class name of h-4 and  
**[4:02:39]** W-4 the type is going to be  
**[4:02:42]** button and on click what we are going to  
**[4:02:45]** do is we're going to call on  
**[4:02:48]** remove this specific URL whoops that we  
**[4:02:52]** are iterating over so this specific URL  
**[4:02:54]** we're going to trigger this on remove  
**[4:02:56]** which is going to be I prop perfect and  
**[4:02:58]** let's also give it a variant of  
**[4:03:03]** destructive and a size of Icon like this  
**[4:03:07]** perfect so now we have that and just uh  
**[4:03:09]** below this div we can go ahead and add a  
**[4:03:12]** next image like like that make sure you  
**[4:03:14]** imported the next image like this  
**[4:03:18]** perfect and now that we have that inside  
**[4:03:20]** I'm going to add a Field property a  
**[4:03:22]** class name of object D cover and I'm  
**[4:03:26]** also going to add an ALT which is image  
**[4:03:29]** and source is going to be URL like this  
**[4:03:33]** perfect and now just outside of that but  
**[4:03:36]** still inside of this main wave we're  
**[4:03:38]** going to add the CLD upload uh widget  
**[4:03:41]** like this so let's go ahead  
**[4:03:44]** and first let's import this from next-  
**[4:03:47]** cloudinary like  
**[4:03:50]** that and let's go ahead uh and let's  
**[4:03:53]** write on upload here to be on  
**[4:03:57]** upload which is what we a function we  
**[4:04:00]** defined right here and now we have to  
**[4:04:03]** give it an upload pres so go ahead and  
**[4:04:05]** write upload pres it right here now what  
**[4:04:07]** do you write here well you have what you  
**[4:04:10]** have to do is go into your cloud inary  
**[4:04:13]** and go and find the settings right here  
**[4:04:16]** well I cannot zoom in that far but if  
**[4:04:18]** you can see the settings right here in  
**[4:04:20]** the lower left corner go ahead and click  
**[4:04:22]** in the settings in the cloud inera here  
**[4:04:24]** wait for this to load and you click on  
**[4:04:27]** upload under product environment  
**[4:04:29]** settings right here and you're going to  
**[4:04:31]** go ahead you can see in my upload  
**[4:04:33]** presents here I'm going to zoom in a  
**[4:04:35]** little bit I have a lot of things here  
**[4:04:36]** you're probably if this is your first  
**[4:04:38]** time using Cloud inary you're not going  
**[4:04:39]** to have this you're probably just going  
**[4:04:41]** to have the ml default what you have to  
**[4:04:43]** do is Click add upload pres right here  
**[4:04:46]** so go ahead and press add upload pres  
**[4:04:50]** and make sure the signing mode is  
**[4:04:53]** unsigned this is very very important so  
**[4:04:56]** I'm going to zoom in see signing mode  
**[4:04:58]** needs to be unsigned and this is your  
**[4:05:00]** present name so you can copy that  
**[4:05:01]** already and click save at the top and  
**[4:05:04]** you can see I have the newest present  
**[4:05:06]** right here and mode is unsigned and it's  
**[4:05:08]** red that's what we need perfect and now  
**[4:05:11]** I'm going to go back in my code and I'm  
**[4:05:13]** to paste that upload preset right here  
**[4:05:16]** there we go that's exactly what I need  
**[4:05:18]** and now inside we're going to open this  
**[4:05:21]** uh render that clld upload widget is  
**[4:05:24]** expecting so open an object like that go  
**[4:05:27]** ahead and open the props and D structure  
**[4:05:30]** the open immediately like that and go  
**[4:05:32]** ahead and uh return a function and let's  
**[4:05:37]** write Con on click it's going to be an  
**[4:05:40]** arrow function which is just going to  
**[4:05:41]** call open like this and now we're going  
**[4:05:46]** to go ahead and return a  
**[4:05:48]** button like that which is going to hold  
**[4:05:51]** image plus icon which you can import  
**[4:05:55]** from Lucid react so image plus like  
**[4:05:58]** this great uh now that we have the image  
**[4:06:02]** plus icon it is a self closing tab and  
**[4:06:04]** let's give it a class name of h-4 W-4  
**[4:06:07]** and  
**[4:06:09]** mr-2 like this perfect and let's go  
**[4:06:11]** ahead and just give this a type of  
**[4:06:13]** button disabled to be uh  
**[4:06:18]** disabled like that variant is going to  
**[4:06:21]** be  
**[4:06:22]** secondary on click is going to be on  
**[4:06:25]** click so this is going to be a button  
**[4:06:27]** which is going to actually open the  
**[4:06:28]** cloud inary widget and this was to  
**[4:06:30]** iterate over uploaded images uh right  
**[4:06:33]** here perfect that's it that's all we  
**[4:06:35]** need uh for the image upload so now we  
**[4:06:38]** can go back uh in our upload form so  
**[4:06:41]** let's go and find our upload form I'm  
**[4:06:44]** going to close everything I'm going in  
**[4:06:46]** app folder in dashboard store ID routes  
**[4:06:50]** Billboards uh compon sorry billboard ID  
**[4:06:52]** components billboard form right here and  
**[4:06:56]** what I'm going to do is I'm going to  
**[4:06:57]** copy this form field right here so it's  
**[4:07:00]** a self-closing tag so be careful how you  
**[4:07:02]** copy it and I'm going to go outside of  
**[4:07:04]** this div with  
**[4:07:06]** grids right here and I'm going to paste  
**[4:07:08]** it here just make sure you indent it  
**[4:07:11]** properly like this  
**[4:07:14]** there we go I'm going to save and now  
**[4:07:16]** you can see if I refresh right here yeah  
**[4:07:19]** so make sure you refresh your  
**[4:07:20]** application if you're shut it down there  
**[4:07:22]** now I have two labels here and I'm going  
**[4:07:24]** to replace this one with image image URL  
**[4:07:29]** and the label here is going to be  
**[4:07:31]** background image like this there we go  
**[4:07:34]** and instead of having an input here I'm  
**[4:07:37]** going to have my new component image  
**[4:07:39]** upload which you can import from at/  
**[4:07:41]** components UI image upload like I did uh  
**[4:07:45]** right here great and now that we have  
**[4:07:48]** that uh we can go ahead and add it some  
**[4:07:51]** values so it has an error now because we  
**[4:07:53]** have not passed in any values so let's  
**[4:07:56]** go ahead and add those so value is going  
**[4:07:58]** to be field. value question mark in that  
**[4:08:03]** case we're going to pass it inside an  
**[4:08:05]** array because yes billboard only takes  
**[4:08:07]** one image but uh our image upload  
**[4:08:10]** expects an array of those so we're going  
**[4:08:12]** to mock it we're we going to create an  
**[4:08:14]** empty array and inside I'm going to put  
**[4:08:16]** field. value otherwise if the current  
**[4:08:19]** billboard has no image which're just  
**[4:08:21]** going to pass in the empty array like  
**[4:08:23]** this great and now you can see it looks  
**[4:08:26]** much better and I think in my image  
**[4:08:28]** upload component I forgot to add some  
**[4:08:31]** text to this button so let's quickly go  
**[4:08:33]** back inside image upload let's find this  
**[4:08:36]** button which says image plus and just  
**[4:08:37]** below that add uh upload an image there  
**[4:08:41]** we go now it looks better and now we can  
**[4:08:43]** go back into the billboard form and add  
**[4:08:46]** uh the necessary fields to this so  
**[4:08:48]** besides the value it's also going to  
**[4:08:50]** have disabled which is going to be  
**[4:08:51]** mapped to loading like that it's going  
**[4:08:54]** to have onchange which is going to  
**[4:08:56]** accept the URL and it's going to called  
**[4:08:58]** field. onchange on that  
**[4:09:01]** URL and we're also going to have on  
**[4:09:04]** remove and that is going to called  
**[4:09:07]** field.on change and just remove well  
**[4:09:10]** it's going to completely remove the URL  
**[4:09:13]** perfect  
**[4:09:13]** so I think we are ready to try this now  
**[4:09:16]** let's go ahead and let's click upload  
**[4:09:18]** image I'm going to click browse I'm  
**[4:09:20]** going to select a billboard and there we  
**[4:09:22]** go it's uploading my assets and what  
**[4:09:24]** happened well this is actually a good  
**[4:09:27]** sign this is working as intendent but  
**[4:09:30]** the problem is we are using uh next  
**[4:09:33]** image in this image upload component you  
**[4:09:35]** can see it right here and whenever we  
**[4:09:37]** use that if we are using foreign hosts  
**[4:09:39]** and sources such as Cloud inary we have  
**[4:09:42]** to add this host name to our next config  
**[4:09:46]** so you can either copy it from here so  
**[4:09:49]** rest. cloudinary dcom or you can just  
**[4:09:52]** watch what I do so I'm going to close  
**[4:09:53]** everything here I'm going to go in my  
**[4:09:56]** next. config.js and I'm going to uh  
**[4:09:59]** modify this to write domains sorry  
**[4:10:03]** images domains and open an array and  
**[4:10:06]** just paste rest. cloudinary dcom inside  
**[4:10:09]** so I'm going to zoom in so you can see  
**[4:10:10]** nice uh go open an images object domains  
**[4:10:14]** array rest. cloudinary dcom or you can  
**[4:10:18]** also just click here so see more info  
**[4:10:21]** and it's going to take you to some other  
**[4:10:24]** ways you can build this you can also use  
**[4:10:25]** the remote patterns if you want to uh  
**[4:10:28]** but you can see that uh this is saying  
**[4:10:31]** that this is the older version but for  
**[4:10:33]** me it's still working the domains way if  
**[4:10:35]** it's not working for you if you're  
**[4:10:37]** watching this into the future perhaps  
**[4:10:38]** it's completely deprecated but I've been  
**[4:10:40]** using this in every project it's much  
**[4:10:42]** simpler for me you can go ahead uh and  
**[4:10:45]** add it in this way great so now I'm just  
**[4:10:48]** going to go back to my project and what  
**[4:10:51]** I recommend you do after you modified  
**[4:10:53]** next uh. config.js go ahead and shut  
**[4:10:56]** down your application and run it again  
**[4:10:59]** because technically it the hot reload  
**[4:11:02]** works with next. config.js but in my  
**[4:11:04]** opinion it always causes very slow uh  
**[4:11:08]** development great now let's try again so  
**[4:11:10]** I'm going to go ahead and upload my  
**[4:11:12]** billboard let's see what happens let's  
**[4:11:14]** see if this works I'm going to click  
**[4:11:15]** done and there we go my image is right  
**[4:11:18]** here and if I click remove there we go  
**[4:11:20]** it's gone perfect that's exactly what I  
**[4:11:24]** wanted and now uh what we have to do is  
**[4:11:28]** obviously we have to modify all of the  
**[4:11:30]** routes inside of the billboard form so  
**[4:11:33]** let's go ahead uh and let's do that so  
**[4:11:35]** I'm going to go uh in my app folder  
**[4:11:38]** inside my dashboard store ID routes  
**[4:11:40]** Billboards billboard ID components  
**[4:11:42]** billboard  
**[4:11:43]** form and let's go ahead and let's  
**[4:11:46]** actually modify this routes so first  
**[4:11:49]** let's do the onsubmit so the route is  
**[4:11:52]** not going to be SL API SL stores and I  
**[4:11:55]** know we don't have the API route yet but  
**[4:11:57]** I want to prepare it either way so  
**[4:12:00]** instead of SL API SL stores it's going  
**[4:12:03]** to be SL API slop a special object  
**[4:12:08]** actually we can use this so/ API  
**[4:12:10]** slams. store ID and then we're going to  
**[4:12:13]** go slash Billboards like this but we  
**[4:12:18]** have to modify this just a little bit so  
**[4:12:20]** I'm going to expand this like that so  
**[4:12:23]** instead of patch it's going to be post  
**[4:12:26]** so on submit we're going to set await  
**[4:12:28]** axio that post SL API SL params that  
**[4:12:32]** store ID SL Billboards like this but I'm  
**[4:12:36]** going to wrap this in an if Clause so if  
**[4:12:39]** we have initial data in that case that  
**[4:12:41]** means that I don't want to post but I  
**[4:12:44]** want to edit the current billboard so  
**[4:12:47]** you can see how we have to create some  
**[4:12:49]** modifications so go ahead and copy this  
**[4:12:51]** and paste it here and then this is going  
**[4:12:54]** to be our block for updating so leave  
**[4:12:57]** the low the bottom one as it is but  
**[4:12:59]** change the second one to patch like this  
**[4:13:02]** and then the route has to be updated as  
**[4:13:04]** well instead of Slash Billboards is  
**[4:13:06]** going to go to slash that specific uh  
**[4:13:10]** perm. billboard ID like that perfect so  
**[4:13:15]** that's what we're going to do if initial  
**[4:13:17]** data exists in that case we're going to  
**[4:13:19]** patch the/ API slash this store slash  
**[4:13:23]** Billboards of that store slash that  
**[4:13:25]** specific billboard ID otherwise we're  
**[4:13:28]** going to go to SL API same thing but  
**[4:13:31]** just slash Billboards because we are  
**[4:13:33]** creating a new one perfect and now  
**[4:13:36]** instead of uh changing it manually here  
**[4:13:39]** uh because it can either be updated or  
**[4:13:41]** created I'm just going to pass in the  
**[4:13:43]** toast message which is a component we  
**[4:13:46]** defined right here above so if we have  
**[4:13:48]** initial data in that case we're going to  
**[4:13:49]** trigger billboard updated otherwise I'm  
**[4:13:52]** going to say billboard created perfect  
**[4:13:55]** this something went wrong can stay the  
**[4:13:58]** same and now let's do the same thing for  
**[4:14:00]** the on delete function right here so  
**[4:14:03]** instead of running SL API stores it's  
**[4:14:06]** going to be/ API slams. store ID SL  
**[4:14:11]** billboards  
**[4:14:13]** slash uh par. billboard ID like this  
**[4:14:19]** perfect and after saying store deleted  
**[4:14:22]** we're just going to say billboard  
**[4:14:24]** deleted like that uh and for this error  
**[4:14:28]** message well Billboards will not be able  
**[4:14:30]** to be deleted if they have an active  
**[4:14:32]** category so let's just give a more  
**[4:14:34]** informative message here make sure you  
**[4:14:36]** removed uh just all  
**[4:14:40]** categories using this billboard like  
**[4:14:43]** that so it's a descriptive message to  
**[4:14:45]** why something could go wrong uh perfect  
**[4:14:48]** I think that that is pretty much uh  
**[4:14:51]** everything we need before we start  
**[4:14:54]** actually developing our API routes for  
**[4:14:57]** this so I'm going to refresh this and  
**[4:15:00]** now uh we're going to go ahead and we're  
**[4:15:02]** going to create the APA  
**[4:15:04]** routes so let's go ahead and let's go in  
**[4:15:07]** our API folder right  
**[4:15:10]** here and inside I'm going to create a  
**[4:15:13]** new folder this folder is going to be  
**[4:15:16]** called store  
**[4:15:18]** ID that this might make sense if you  
**[4:15:20]** look back in my dashboard routes  
**[4:15:24]** billboard billboard form you can see  
**[4:15:27]** that when I update I'm going immediately  
**[4:15:29]** to the store ID so that's why I created  
**[4:15:32]** a new API route which goes immediately  
**[4:15:34]** to the store ID like this and then  
**[4:15:37]** inside I'm going to create a new folder  
**[4:15:40]** uh which is going to go to billboards  
**[4:15:43]** like that and let's create a routee  
**[4:15:45]** inside so route. TS inside and first we  
**[4:15:48]** have to create our post route which is  
**[4:15:50]** going to be able to create a new  
**[4:15:52]** billboard under the store so for that we  
**[4:15:54]** can actually go in our stores route. TS  
**[4:15:58]** and I'm going to just copy this entire  
**[4:16:01]** uh thing right here so then I can go  
**[4:16:03]** back into Billboards route. DS and I can  
**[4:16:06]** paste it here and now we're going to  
**[4:16:08]** change uh what's not needed for us so  
**[4:16:11]** first things first what I want to modify  
**[4:16:14]** is that I'm not getting the name from  
**[4:16:16]** the body instead I'm getting the label  
**[4:16:18]** and the image URL like that so let's  
**[4:16:22]** modify it first if there is no label in  
**[4:16:24]** that case I'm going to write label is  
**[4:16:26]** required and then I'm going to copy this  
**[4:16:28]** and paste it and do the same thing for  
**[4:16:30]** image URL so I'm just going to write  
**[4:16:33]** image URL is required and I'm just going  
**[4:16:35]** to expand so you can see more of the  
**[4:16:37]** code and I'm not creating a store I'm  
**[4:16:39]** creating a billboard like that so a wait  
**[4:16:42]** pris db. billboard. create like that and  
**[4:16:47]** I'm not passing in the name I'm passing  
**[4:16:49]** in the label and I'm passing in the  
**[4:16:51]** image URL like this and I'm also not  
**[4:16:55]** passing in the user ID like that uh but  
**[4:17:00]** I am passing a store ID so go ahead and  
**[4:17:02]** write store ID parents. store ID whoops  
**[4:17:07]** let's just see uh oh yes we have to add  
**[4:17:09]** the params to this post method my  
**[4:17:11]** apologies so go ahead and add the params  
**[4:17:16]** here and let's add the typing so parms  
**[4:17:19]** is an object which has store ID which is  
**[4:17:22]** a type of string inside now how do we  
**[4:17:25]** have this store ID well because of our  
**[4:17:27]** API structure it goes slash API SL store  
**[4:17:31]** ID slash Billboards so that's how I  
**[4:17:34]** always have the store ID and in this  
**[4:17:37]** store ID API we're going to add routes  
**[4:17:39]** for products and categories and  
**[4:17:41]** everything else so always in our params  
**[4:17:43]** we'll have access to store ID so we can  
**[4:17:46]** always check uh that we are doing things  
**[4:17:48]** in a correct store perfect so for that  
**[4:17:52]** we also have to do a couple of more  
**[4:17:54]** changes so first let's finish this so  
**[4:17:57]** label image URL and store ID and  
**[4:17:59]** parents. store ID like this perfect now  
**[4:18:04]** let's go ahead and just check if by  
**[4:18:06]** chance there is no store ID so  
**[4:18:10]** if there is no parents with store ID  
**[4:18:13]** in that case you can just go ahead and  
**[4:18:15]** copy this and paste it here and just say  
**[4:18:19]** store ID is required like that perfect  
**[4:18:24]** and in the next response. Json we are  
**[4:18:27]** going to return of course the billboard  
**[4:18:29]** and change this to Billboards post like  
**[4:18:33]** this so you have a better knowledge of  
**[4:18:36]** your errors in the terminal perfect and  
**[4:18:39]** now I just want to go ahead and add a  
**[4:18:42]** another check to this so what I want to  
**[4:18:45]** do is I want to confirm that this store  
**[4:18:49]** ID actually exists for this user so I'm  
**[4:18:52]** going to add cons store by user ID is  
**[4:18:55]** equal to await Prisma db. store. find  
**[4:19:00]** first  
**[4:19:02]** where ID is parents the store ID so it's  
**[4:19:05]** the ID of the store and user ID is the  
**[4:19:09]** current user ID so what I'm doing here  
**[4:19:12]** is I'm trying to find the store uh that  
**[4:19:16]** is passed in this store ID and because  
**[4:19:19]** this user can now technically steal  
**[4:19:22]** someone else's store ID and create a  
**[4:19:24]** billboard in their store even if they  
**[4:19:27]** are authenticated all we check for now  
**[4:19:30]** is that they are uh authorized right  
**[4:19:32]** here uh sorry let's instead of  
**[4:19:34]** unauthorized let's actually write  
**[4:19:36]** unauthenticated here it's a proper  
**[4:19:38]** message so if there is no user ID that  
**[4:19:40]** means the user is not authenticated at  
**[4:19:43]** so what we have to do here is check if  
**[4:19:46]** there is no store by user ID so if the  
**[4:19:50]** user uh if the store ID the user is  
**[4:19:52]** requesting in combination with their  
**[4:19:54]** user ID is not available that means that  
**[4:19:57]** the user is trying to update someone  
**[4:19:59]** else's store which is not something we  
**[4:20:01]** want to allow so in that case I'm going  
**[4:20:04]** to return new next  
**[4:20:07]** response unauthentic sorry unauthorized  
**[4:20:13]** with a status of  
**[4:20:16]** 403 like that so unauthenticated means  
**[4:20:21]** that the user is not even logged in but  
**[4:20:23]** unauthorized mean that user is logged in  
**[4:20:26]** but does not have the permission to  
**[4:20:28]** modify what they are trying to modify so  
**[4:20:31]** that's the check that we're doing right  
**[4:20:34]** here perfect so we have the billboard we  
**[4:20:36]** are creating the billboard with the  
**[4:20:38]** label and image URL and we have the  
**[4:20:41]** store ID perfect and while we are here  
**[4:20:44]** uh I just want to reuse this so I'm  
**[4:20:47]** going to copy this entire thing again  
**[4:20:50]** and I'm going to add another route to  
**[4:20:52]** get all of our Billboards so go ahead  
**[4:20:55]** and rename this to get you can leave the  
**[4:20:57]** store ID right here we are actually not  
**[4:21:00]** going to need the body the user nothing  
**[4:21:03]** so you can remove all of these checks  
**[4:21:06]** just leave uh this store ID like that  
**[4:21:09]** and we're not going to need to do this  
**[4:21:10]** check either and instead here we're  
**[4:21:12]** going to write Billboards so we're going  
**[4:21:15]** to get all Billboards find many like  
**[4:21:18]** that uh and all we're going to do is  
**[4:21:20]** write where store ID is equal to param  
**[4:21:24]** store ID like this perfect and we are  
**[4:21:27]** going to send all of those Billboards  
**[4:21:29]** and I'm going to change this error uh to  
**[4:21:32]** get there we go so we're going to use  
**[4:21:33]** this on the front end we're going to go  
**[4:21:35]** slash API slash this store ID slash  
**[4:21:39]** Billboards in a get route and that is  
**[4:21:42]** going to load all Billboards that are  
**[4:21:44]** available uh in that store perfect so  
**[4:21:48]** that's exactly uh what we want great and  
**[4:21:52]** now let's go ahead and let's actually  
**[4:21:54]** create the routes for a specific  
**[4:21:57]** billboard so inside my Billboards folder  
**[4:22:00]** in the API I'm going to create a new  
**[4:22:02]** folder billboard ID like this so similar  
**[4:22:06]** to store ID and you can actually go into  
**[4:22:09]** store ID right here and copy everything  
**[4:22:12]** inside side because we are going to need  
**[4:22:13]** both patch uh and uh both patch and  
**[4:22:18]** delete functions here and we're also  
**[4:22:20]** going to add a get function inside but  
**[4:22:23]** that's going to be for later so go  
**[4:22:24]** inside build board ID and create a new  
**[4:22:26]** route. DS inside and paste everything  
**[4:22:30]** just like that and now let's go ahead  
**[4:22:33]** and modify this a little bit so instead  
**[4:22:34]** of having store ID in our pars we we  
**[4:22:37]** still have it but the only thing we're  
**[4:22:39]** going to need is the Billboard ID so we  
**[4:22:41]** use the same thing we just replace this  
**[4:22:43]** with billboard ID like that perfect and  
**[4:22:48]** uh what I'm going to do now right  
**[4:22:51]** here besides having billboard ID I also  
**[4:22:54]** actually need the store ID so store ID  
**[4:22:56]** is a string and a billboard ID is a  
**[4:22:59]** string as well great so we have the user  
**[4:23:02]** ID we have the body and the same thing  
**[4:23:05]** so we have the label and image URL like  
**[4:23:08]** this so let's change this to label label  
**[4:23:12]** is required let's copy and paste  
**[4:23:15]** this for the image URL like that so  
**[4:23:20]** image URL is required and instead of  
**[4:23:23]** params store ID we're going to check for  
**[4:23:25]** billboard ID like this which is going to  
**[4:23:28]** say billboard ID is required perfect and  
**[4:23:32]** then we're going to go ahead and we're  
**[4:23:34]** going to try and Patch the current store  
**[4:23:36]** so cons store you can actually go in  
**[4:23:38]** your uh billboard route. TS to copy that  
**[4:23:42]** speed up the process so go in your  
**[4:23:45]** basically find this store by user ID so  
**[4:23:48]** just go ahead and you can copy the error  
**[4:23:50]** as well like this go into billboard ID  
**[4:23:53]** route. Cs and just paste that here and  
**[4:23:56]** it's going to do the very same thing  
**[4:23:59]** perfect and now what we have to do is  
**[4:24:01]** instead of updating the store we're  
**[4:24:03]** going to write billboard here so  
**[4:24:05]** billboard Prisma db. billboard update  
**[4:24:09]** menu ID par. billboard ID like that and  
**[4:24:14]** the data we are going to pass uh it  
**[4:24:17]** doesn't need the user ID and the data we  
**[4:24:19]** are going to pass is label and image URL  
**[4:24:21]** because those are the only things we can  
**[4:24:23]** update and just pass in that billboard  
**[4:24:25]** right here and change this to billboard  
**[4:24:29]** patch great so we just modified this  
**[4:24:31]** patch to work with Billboards and we  
**[4:24:34]** have the store ID and billboard ID in  
**[4:24:36]** the patterns because of our API  
**[4:24:38]** structure which has store ID and  
**[4:24:39]** billboard ID we are checking for the  
**[4:24:42]** label and image URL the same way we did  
**[4:24:45]** inside the post function right here and  
**[4:24:48]** we're also checking if the user is  
**[4:24:49]** trying to do something in someone else's  
**[4:24:52]** store so we add this layer of protection  
**[4:24:55]** by checking if the user is unauthorized  
**[4:24:57]** by chance and now let's modify the  
**[4:24:59]** delete function in the very uh same way  
**[4:25:04]** so in order to do that uh what I'm going  
**[4:25:06]** to do is I'm going to add a billboard ID  
**[4:25:09]** here as well so go ahead and add  
**[4:25:11]** billboard ID  
**[4:25:13]** string uh so the same thing uh we did  
**[4:25:16]** here so in our params in the delete  
**[4:25:18]** function we have the store ID and  
**[4:25:21]** billboard ID and what we're going to  
**[4:25:23]** check first is if we are unauthenticated  
**[4:25:26]** then we're going to check if there is no  
**[4:25:27]** billboard ID and we're going to write  
**[4:25:30]** billboard ID is required let me just  
**[4:25:32]** check if I checked that yeah I I moved  
**[4:25:34]** that great we're going to check that and  
**[4:25:37]** then we're just going to check for the  
**[4:25:38]** very same thing here so I'm going to  
**[4:25:39]** write store by user ID and I'm just  
**[4:25:42]** going to copy this thing and I'm going  
**[4:25:44]** to paste it in here like that perfect  
**[4:25:48]** and then instead of deleting the store  
**[4:25:51]** we're going to delete the billboard so  
**[4:25:53]** Prisma be. billboard. delet money and  
**[4:25:56]** the ID is going to be store. billboard  
**[4:25:59]** ID like  
**[4:26:01]** that perfect uh and we are going to  
**[4:26:04]** return that deleted billboard and I'm  
**[4:26:06]** going to change this error to billboard  
**[4:26:09]** like that perfect so now we successfully  
**[4:26:13]** finished this but I want to add just one  
**[4:26:16]** more route here so I'm going to go ahead  
**[4:26:19]** and I'm going to copy this delete  
**[4:26:21]** function right  
**[4:26:23]** here and what I'm going to do is I'm  
**[4:26:26]** going to add uh to the top another  
**[4:26:28]** function called get like this so I copy  
**[4:26:32]** the delete function because it's very  
**[4:26:34]** similar so I need instead of store ID  
**[4:26:37]** all I need is a billboard ID in this  
**[4:26:40]** case so we don't need that in our  
**[4:26:41]** parameter matters and also we don't need  
**[4:26:44]** to be authenticated to get the single  
**[4:26:47]** billboard uh and we don't need this  
**[4:26:49]** store ID and we don't need this check so  
**[4:26:51]** all I need is a billboard and instead of  
**[4:26:54]** delete manyu I need find unique like  
**[4:26:56]** this where ID is params billboard. ID  
**[4:27:00]** and the error is going to be billboard  
**[4:27:02]** get like this there we go so we have  
**[4:27:04]** finished the entire uh API we have the  
**[4:27:08]** individual get the individual patch and  
**[4:27:11]** the IND idual uh Delete right here  
**[4:27:15]** perfect so I'm just going to collapse  
**[4:27:16]** this so you can see better so we have  
**[4:27:18]** three  
**[4:27:19]** routes right here perfect and I'm going  
**[4:27:22]** to remove un needed space here great uh  
**[4:27:26]** and what I'm going to do next is I'm  
**[4:27:29]** going to go ahead uh and try and create  
**[4:27:32]** this so apparently we it should all work  
**[4:27:35]** now because we have the post right right  
**[4:27:37]** here so let's go ahead and let's find uh  
**[4:27:41]** our form so billboard form right here  
**[4:27:44]** let's check if the apis are correct so  
**[4:27:46]** for post we have SL API SL param store  
**[4:27:49]** ID Billboards data let's go ahead and  
**[4:27:52]** see if that is correct so I'm going to  
**[4:27:54]** refresh this I'm going to go ahead uh  
**[4:27:58]** and upload an image here for example  
**[4:28:00]** this  
**[4:28:02]** one and I'm going to write test  
**[4:28:05]** billboard like that and I'm going to  
**[4:28:07]** immediately open my network console so I  
**[4:28:10]** can see uh if something will go wrong  
**[4:28:13]** I'm going to uh just a second uh  
**[4:28:16]** preserve log okay and I'm going to click  
**[4:28:19]** create and let's see let's see if we  
**[4:28:21]** have an error so apparently it says  
**[4:28:22]** billboard has been created so let's see  
**[4:28:25]** uh let's see I have a request payload  
**[4:28:27]** here how about the response and there we  
**[4:28:29]** go see I have a new billboard with my  
**[4:28:33]** store ID with my label with my image URL  
**[4:28:36]** perfect so this is working and now I'm  
**[4:28:39]** going to copy this ID from the uh  
**[4:28:43]** response and I'm going to try and  
**[4:28:45]** replace that in place of Slash new and  
**[4:28:48]** there we go now it says edit a billboard  
**[4:28:50]** you can see I'm refreshing and it's  
**[4:28:52]** loading the exact image that I want with  
**[4:28:54]** a test billboard so I'm going to modify  
**[4:28:56]** the label now and save changes and see  
**[4:28:58]** if the update works it says billboard  
**[4:29:00]** updated so I'm going to refresh again  
**[4:29:03]** and there we go that works as well  
**[4:29:05]** perfect so what I want to do is that  
**[4:29:08]** after we save our changes I think we  
**[4:29:11]** should redirect to slash Billboards  
**[4:29:14]** right so we can actually see all of the  
**[4:29:17]** Billboards in our table so I'm going to  
**[4:29:19]** do that real quick so let's go back uh  
**[4:29:22]** in our submit function  
**[4:29:25]** here and after this uh success message  
**[4:29:28]** actually before it we're going to write  
**[4:29:30]** router. push I'm going to open backck  
**[4:29:34]** slash parents. store ID SL Billboards  
**[4:29:39]** like that great so now I'm going to to  
**[4:29:42]** refresh  
**[4:29:44]** this and I'm going to go ahead and write  
**[4:29:47]** test billboard 3 I'm going to save  
**[4:29:49]** changes and there we go I'm back on my  
**[4:29:51]** Billboards page and this is where we're  
**[4:29:52]** going to add the table which is going to  
**[4:29:55]** actually load all of our  
**[4:29:58]** Billboards now let's continue and let's  
**[4:30:01]** actually create the data table to load  
**[4:30:03]** our Billboards so first thing I want to  
**[4:30:06]** actually do is I just want to go in my  
**[4:30:08]** billboard form so I already have that  
**[4:30:11]** opened and and I just want to see if  
**[4:30:12]** there is something unused here for  
**[4:30:14]** example we have this API alert so we can  
**[4:30:17]** remove that and we also have this origin  
**[4:30:19]** we can remove that hook as well and that  
**[4:30:22]** import I just want to clean up my  
**[4:30:23]** components because we're not going to  
**[4:30:25]** need any of those in this form we have  
**[4:30:28]** right here second of all I can see that  
**[4:30:30]** my billboard is not active right here in  
**[4:30:33]** the navigation bar when I'm here so  
**[4:30:35]** let's quickly go to the main nav  
**[4:30:37]** component so inside components main nav  
**[4:30:40]** and let's see yes so I'm missing the  
**[4:30:43]** multiple so Billboards instead of  
**[4:30:45]** billboard and there we go now it's  
**[4:30:47]** active perfect I'm going to close  
**[4:30:49]** everything and I'm going to go inside  
**[4:30:50]** app dashboard routes Billboards and  
**[4:30:54]** page. DSX so this is where uh we just  
**[4:30:58]** added the billboard client and what I  
**[4:31:00]** want to do now is I want to use Prisma  
**[4:31:02]** to fetch all existing Billboards and we  
**[4:31:04]** have already created some if you haven't  
**[4:31:07]** go ahead and use the form to create one  
**[4:31:09]** so what I'm going to write is uh const  
**[4:31:12]** Billboards right here and I'm going to  
**[4:31:14]** use a weight so in order to use a weight  
**[4:31:17]** I need to make this  
**[4:31:20]** asynchronous like that and then I can  
**[4:31:23]** add Prisma DB from add/ liip Prisma DB  
**[4:31:26]** I'm going to separate this components  
**[4:31:28]** and I'm going to say Prisma db.  
**[4:31:30]** billboard. find many like this but of  
**[4:31:35]** course I can just find all of the  
**[4:31:37]** Billboards I want to find Billboards  
**[4:31:39]** specific for this active store so for  
**[4:31:42]** that I'm going to go ahead and add  
**[4:31:43]** params in This Server component so I'm  
**[4:31:46]** going to destructure params from the  
**[4:31:47]** props and I'm going to give it a type so  
**[4:31:49]** parms has a store ID which is a type of  
**[4:31:53]** string like that and then I can go ahead  
**[4:31:56]** and add an object here and write where  
**[4:31:59]** store ID is equal to param store ID like  
**[4:32:02]** that and I'm also going to order by  
**[4:32:05]** newest so I'm going to write created at  
**[4:32:07]** descending like that perfect so now I  
**[4:32:10]** have my billboards and what I can do is  
**[4:32:13]** I can pass them as data to the billboard  
**[4:32:15]** client so I'm going to write data uh  
**[4:32:18]** Billboards like this and now I'm going  
**[4:32:22]** to go inside my billboard client and I'm  
**[4:32:25]** just going to write an interface here so  
**[4:32:27]** interface billboard client props the  
**[4:32:30]** data is going to be  
**[4:32:32]** billboard from at Prisma client and I'm  
**[4:32:36]** going to move that to the top because  
**[4:32:37]** it's a global import and it's going to  
**[4:32:39]** be an array like that so I'm just going  
**[4:32:41]** to go ahead and add react. FC billboard  
**[4:32:45]** client props and I'm going to  
**[4:32:46]** destructure the data and then I can  
**[4:32:48]** change this hardcoded Billboards into a  
**[4:32:52]** dynamic text so I'm going to use back  
**[4:32:53]** ticks like this and I'm going to replace  
**[4:32:56]** this zero with data. length like this  
**[4:33:00]** and there we go it says Billboards one  
**[4:33:02]** so if I go ahead and create a new  
**[4:33:04]** billboard for example I'm going to go  
**[4:33:06]** ahead and try that now so I'm going to  
**[4:33:09]** click done and test and create and let's  
**[4:33:12]** see if that is going to change the  
**[4:33:14]** number it does Billboards to perfect so  
**[4:33:17]** that works now and what we have to do  
**[4:33:19]** now is we have to add a data table now  
**[4:33:23]** let's go ahead and go into shaten UI so  
**[4:33:27]** let's talk about data tables for a  
**[4:33:28]** second so I fully agree with what shaten  
**[4:33:32]** says here every data table or data grid  
**[4:33:34]** I've created has been unique they all  
**[4:33:37]** behave differently have specific sorting  
**[4:33:39]** and filtering requirements and work with  
**[4:33:41]** different data sources it doesn't make  
**[4:33:43]** sense to combine all of these variations  
**[4:33:45]** into a single component if we do that  
**[4:33:48]** we'll lose the flexibility that headless  
**[4:33:50]** UI provides so instead of a data table  
**[4:33:52]** component I thought it would be more  
**[4:33:54]** helpful to provide a guide on how to  
**[4:33:56]** build your own and I fully agree with  
**[4:33:58]** this uh don't worry we still have a  
**[4:34:01]** table component if that's what you're  
**[4:34:03]** looking at yes this exists and you can  
**[4:34:05]** add that like that and we are going to  
**[4:34:07]** add that but we're talking about data  
**[4:34:09]** table so this is a completely uni Unique  
**[4:34:12]** Kind of table who knows what we want to  
**[4:34:14]** filter who knows if we want to have this  
**[4:34:16]** checkbox who knows if we want to sort  
**[4:34:18]** have these columns or actions or  
**[4:34:20]** paginations so all of this is very  
**[4:34:22]** custom right so that's why instead of  
**[4:34:25]** having a single component here we have  
**[4:34:27]** the instructions on how to build our own  
**[4:34:30]** data table so please go onto this  
**[4:34:32]** website because I'm going to copy some  
**[4:34:34]** code from uh this steps right here we're  
**[4:34:38]** not going to write everything uh  
**[4:34:40]** ourselves because it doesn't make sense  
**[4:34:42]** we would not be using shaten uh uh  
**[4:34:45]** Library the way it's supposed to be used  
**[4:34:47]** so uh go ahead and find the data table  
**[4:34:51]** right here in  
**[4:34:53]** sidebar and let's start with the  
**[4:34:55]** installation so I'm going to copy this  
**[4:34:57]** right here and I'm going to install that  
**[4:35:00]** package first so I'm going to go into  
**[4:35:02]** the  
**[4:35:03]** terminal I'm going to shut down and npx  
**[4:35:06]** shat cn- at latest ad table like this  
**[4:35:11]** and just confirm that you want that and  
**[4:35:13]** there we go and the second thing we need  
**[4:35:15]** is a dependency so the underlying  
**[4:35:17]** Library behind this data table that uh  
**[4:35:19]** shaten uses is 10stack so let's go ahead  
**[4:35:23]** and copy that as well and we're going to  
**[4:35:25]** install this mpm package so mpm install  
**[4:35:28]** at 10stack SL  
**[4:35:31]** react-table so go ahead and press enter  
**[4:35:34]** on that as well and just wait a couple  
**[4:35:36]** of seconds for this to install and after  
**[4:35:39]** this is done you can go ahead and mpm  
**[4:35:41]** run Dev again and just refresh your  
**[4:35:45]** page and make sure it's working so what  
**[4:35:48]** we're going to do right now uh is we're  
**[4:35:51]** actually going to well you you can kind  
**[4:35:53]** of see here we're going to create a  
**[4:35:55]** similar data structure like this we're  
**[4:35:57]** going to have columns and we're going to  
**[4:35:59]** have the page so in our case the client  
**[4:36:02]** is going to be the page The Columns is  
**[4:36:04]** going to be something we are going to  
**[4:36:05]** create and data table is going to be  
**[4:36:06]** reusable so we not going to put it  
**[4:36:08]** inside of this components we're going to  
**[4:36:10]** put it inside of our global components  
**[4:36:12]** because we're going to reuse it uh a  
**[4:36:13]** couple of times uh great so first thing  
**[4:36:16]** we have to do is create this columns uh  
**[4:36:19]** right here so I'm going to go ahead and  
**[4:36:21]** scroll down to these column definitions  
**[4:36:23]** right here and copy this and inside of  
**[4:36:26]** your billboard ID sorry my apologies  
**[4:36:30]** inside of Billboard's folder inside  
**[4:36:32]** components where you have the client.  
**[4:36:34]** DSX which is right here like this go  
**[4:36:37]** ahead and create a new file called  
**[4:36:39]** columns. DSX like that and paste the  
**[4:36:43]** entire thing if for any reason you  
**[4:36:46]** cannot find this column definitions if I  
**[4:36:48]** don't know the documentation has been  
**[4:36:50]** updated and if you are really having  
**[4:36:52]** trouble with this you can pause the  
**[4:36:54]** screen and copy or you can visit my  
**[4:36:56]** GitHub and copy The Columns copy the  
**[4:36:59]** cell actions which we're going to create  
**[4:37:00]** and and copy the data table because I'm  
**[4:37:03]** not going to write it all out I am going  
**[4:37:04]** to use chat cnii otherwise what's the  
**[4:37:07]** point of even using the library if I'm  
**[4:37:08]** not going to use it the way it was  
**[4:37:10]** intended great uh so we can save this  
**[4:37:13]** for now obviously we are going to modify  
**[4:37:15]** it uh according to our  
**[4:37:17]** needs so I want to remove these  
**[4:37:20]** commments here and I want to rename this  
**[4:37:23]** uh from payment to billboard column like  
**[4:37:26]** that and then we also have to change  
**[4:37:29]** that in the column definition right here  
**[4:37:31]** so it's going to have an ID but it's  
**[4:37:33]** also going to have a label which is a  
**[4:37:35]** type of string uh and it's going to have  
**[4:37:37]** created at which is going to be um a  
**[4:37:41]** string as well so I know you might be  
**[4:37:44]** wondering well in our Prisma it's not a  
**[4:37:46]** string it's a date don't worry we're  
**[4:37:48]** going to format before we pass into the  
**[4:37:50]** data table and then we have to modify  
**[4:37:52]** this accessor key and headers according  
**[4:37:54]** to these types right here so the  
**[4:37:55]** accessor key needs to match either ID  
**[4:37:57]** label all created at so I'm going to add  
**[4:38:00]** label here I'm going to add the header  
**[4:38:03]** to the label and I'm going to add  
**[4:38:05]** created at right here to be the accessor  
**[4:38:08]** key and the header for that is going to  
**[4:38:10]** be date like this and we're not going to  
**[4:38:12]** have the third one so you might be  
**[4:38:14]** wondering well why do I need an ID for  
**[4:38:16]** well that's because we will add the  
**[4:38:18]** third one and it's going to be our  
**[4:38:20]** actions from which we will be able to  
**[4:38:22]** copy this ID so that's why we need it  
**[4:38:24]** but we're not going to do uh that right  
**[4:38:26]** this moment for now this is fine so now  
**[4:38:29]** let's go ahead and let's go back in our  
**[4:38:32]** uh page. TSX right here and instead of  
**[4:38:35]** sending the billboard Billboards to the  
**[4:38:37]** billboard client what I'm going to do is  
**[4:38:39]** I'm going to format them so con  
**[4:38:40]** formatted  
**[4:38:42]** Billboards are going to be a type of  
**[4:38:44]** billboard column from do/ component  
**[4:38:48]** columns like that and it's going to be  
**[4:38:50]** an array so go ahead and run Billboards  
**[4:38:53]** do map item and immediately return an  
**[4:38:58]** object like this we're going to have an  
**[4:39:00]** ID of item. ID we're going to have a  
**[4:39:02]** label of item. Lael and we're going to  
**[4:39:05]** have created ad but we have to turn it  
**[4:39:08]** into a string so in order to do that I'm  
**[4:39:10]** going to install a package called date-  
**[4:39:12]** FNS so go ahead go into your terminal  
**[4:39:14]** and just write mpm install date- FNS  
**[4:39:18]** like this and press enter and just wait  
**[4:39:21]** a couple of seconds for it to install  
**[4:39:23]** and mpm run Dev again and refresh your  
**[4:39:27]** page so the you can see my my Styles  
**[4:39:30]** have been lost because I shut down the  
**[4:39:31]** application great and now that I have  
**[4:39:33]** the date FNS I can go ahead go to the  
**[4:39:36]** top of my imports and add import format  
**[4:39:40]** from that date- FNS like this uh and  
**[4:39:45]** then I can use this format right here so  
**[4:39:48]** I'm going to write format like that  
**[4:39:51]** item. created at which is a date and I'm  
**[4:39:54]** going to write 4  
**[4:39:56]** m d comma and then four y like this so  
**[4:40:02]** this specific format perfect uh and then  
**[4:40:05]** instead of sending the data uh which is  
**[4:40:07]** pure Billboards I'm going to send in  
**[4:40:09]** formatted Billboards like that so so we  
**[4:40:11]** have to go inside of our billboard  
**[4:40:13]** client to modify our props instead of  
**[4:40:15]** accepting the billboard we're going to  
**[4:40:17]** accept the billboard column which you  
**[4:40:19]** can get from do/ columns like that and  
**[4:40:22]** then you can remove this billboard right  
**[4:40:25]** here so now what we have to do is uh  
**[4:40:28]** inside of this billboard client right  
**[4:40:31]** here uh we're going to go ahead and  
**[4:40:33]** we're going to add a data table here so  
**[4:40:36]** before we do that we actually have to  
**[4:40:38]** create one so the way we're going to do  
**[4:40:40]** this is you're going to find the step  
**[4:40:42]** three render the table so right here we  
**[4:40:45]** did this uh oh my apologies no so we  
**[4:40:48]** just did the uh number one column  
**[4:40:50]** definitions so now go to step two the  
**[4:40:53]** data table component so there it is this  
**[4:40:55]** is the data table component which we are  
**[4:40:57]** going to use uh so go ahead uh and copy  
**[4:41:00]** this and we're going to put that inside  
**[4:41:03]** of our components UI so inside of here  
**[4:41:06]** create a new file data dot. DSX like  
**[4:41:10]** this and go ahead and paste all of that  
**[4:41:13]** inside again if you cannot find this if  
**[4:41:16]** shat CI documentation changed and this  
**[4:41:18]** is no longer available for any reason  
**[4:41:20]** even though I highly doubt that will  
**[4:41:22]** ever happen uh perhaps it's only going  
**[4:41:24]** to be improved in the future uh you can  
**[4:41:26]** go in my GitHub go ahead and find my  
**[4:41:29]** components UI data table right here and  
**[4:41:32]** then you will have all of this inside  
**[4:41:35]** perfect and now that we have that data  
**[4:41:37]** table we can go back uh into our app  
**[4:41:40]** folder d dashboard routes inside store  
**[4:41:43]** ID Billboards uh and find the client  
**[4:41:46]** component right here the billboard  
**[4:41:48]** client which has this title right here  
**[4:41:51]** uh and just after the separator we're  
**[4:41:53]** going to add the data table which you  
**[4:41:55]** can get from add/ components UI data  
**[4:41:58]** table uh like this so you can see how I  
**[4:42:00]** imported it in a destructing way great  
**[4:42:03]** and what I'm going to pass here now uh  
**[4:42:06]** is the columns like that so I'm going to  
**[4:42:09]** pass the columns which I import from do/  
**[4:42:13]** columns right here so that is the thing  
**[4:42:15]** we created right here with the label  
**[4:42:17]** created at and the date great and we  
**[4:42:20]** have the data so I'm also going to pass  
**[4:42:22]** in the data like here data and there we  
**[4:42:26]** go that's it you see how easy that was  
**[4:42:29]** uh but of course now what's happening is  
**[4:42:32]** that this data table is not as advanced  
**[4:42:34]** as we'd expect first thing I want is the  
**[4:42:38]** search option second thing I want is the  
**[4:42:40]** pagination and the third thing I want is  
**[4:42:42]** the individual actions for these items  
**[4:42:45]** so now we're going to go ahead and do  
**[4:42:47]** that so let's go and look at shaten  
**[4:42:50]** together and see what we have to do so  
**[4:42:53]** we are at step two data table component  
**[4:42:55]** we just copied that thing pasted it in  
**[4:42:57]** our data table and we just added it to  
**[4:42:59]** our billboard client so now let's go all  
**[4:43:02]** the way down uh so after the data table  
**[4:43:05]** we have rendered the table in our own  
**[4:43:07]** way we don't have to follow it  
**[4:43:08]** specifically we're not going to do any  
**[4:43:10]** cell formatting now we are going to do  
**[4:43:12]** row actions but we're going to skip that  
**[4:43:13]** for now I'm going to show you that later  
**[4:43:15]** first thing let's try and add pagination  
**[4:43:18]** together so find the pagination right  
**[4:43:20]** here and we're going to follow this  
**[4:43:22]** together let's go in our data table  
**[4:43:24]** right here and let's see what we have to  
**[4:43:26]** add so we have to add get pagination row  
**[4:43:28]** model uh inside of our input here so  
**[4:43:31]** that looks easy enough so get pagination  
**[4:43:34]** row model like this great and after that  
**[4:43:37]** I have to add that to use react table so  
**[4:43:39]** let me find where that is  
**[4:43:41]** all right it's right here inside this  
**[4:43:43]** function data table so after this get  
**[4:43:46]** core row model I'm going to add get  
**[4:43:48]** pagination uh row model like that it's  
**[4:43:51]** going to be equal to this import with  
**[4:43:54]** which I just added right here and I'm  
**[4:43:55]** going to execute it like this perfect  
**[4:43:59]** all right let's see if that change  
**[4:44:00]** anything H looks like everything's the  
**[4:44:02]** same so let's continue and let's see  
**[4:44:04]** what else we have to do so we just  
**[4:44:06]** updated the functionality but I think  
**[4:44:08]** now is what we're going to do which is  
**[4:44:10]** called controls great so let's see what  
**[4:44:12]** we have to do here it says that we are  
**[4:44:15]** go back into the data table so let's go  
**[4:44:17]** here I'm back in my data table and I'm  
**[4:44:19]** going to add an import of my button at  
**[4:44:21]** the top okay I've added the button let's  
**[4:44:24]** see what else I have to do so I can see  
**[4:44:27]** that first I have to wrap my entire data  
**[4:44:29]** table inside a div you can see that if  
**[4:44:32]** it has a div at the beginning it  
**[4:44:34]** obviously means that it's wrapping the  
**[4:44:35]** entire thing so let's do that first so  
**[4:44:38]** let's find this rounded MD border  
**[4:44:40]** because because that's the same thing  
**[4:44:42]** that's named here and I'm going to call  
**[4:44:44]** div here and I'm going to wrap the  
**[4:44:47]** entire element inside of that there we  
**[4:44:49]** go until the error is gone and I'm going  
**[4:44:52]** to indent it like this great and now  
**[4:44:55]** that I have that it it looks like this  
**[4:44:58]** is supposed to go at the end of the  
**[4:45:00]** entire table okay let's go ahead and try  
**[4:45:03]** that so I'm going to go all the way down  
**[4:45:05]** right here and let's see uh what this  
**[4:45:08]** says so it it tells me to find the end  
**[4:45:10]** of the table that's right here and then  
**[4:45:13]** it says the end of this div so we found  
**[4:45:15]** the end of the table we found the end of  
**[4:45:17]** the div so obviously this is the place  
**[4:45:20]** where we have to add this stuff so if  
**[4:45:22]** you want to you can just copy this  
**[4:45:24]** entire thing right here I'm going to  
**[4:45:26]** paste it like this so let's see what was  
**[4:45:29]** added we have a div with the class name  
**[4:45:31]** Flex items D Center justify end and  
**[4:45:35]** space-x and padding uh on top and bottom  
**[4:45:39]** of four and we have two buttons butons  
**[4:45:41]** one which says previous and one which  
**[4:45:43]** says next the previous one calls table.  
**[4:45:47]** previous page and the next one table.  
**[4:45:51]** next page so pretty logical if you can't  
**[4:45:53]** copy this I I'm giving you some chance  
**[4:45:56]** now to pause the video and write this  
**[4:45:59]** yourself I think this is simple enough  
**[4:46:00]** so we don't have to copy it even great  
**[4:46:03]** and looks like that is it so let me  
**[4:46:06]** check if something has changed there we  
**[4:46:07]** go I now have my previous and next and  
**[4:46:10]** and if you add more than 10 Billboards  
**[4:46:13]** these are going to get automatically  
**[4:46:15]** activated great now let's go back and  
**[4:46:19]** let's see what else we can do so we can  
**[4:46:20]** do sorting but I decided not to do that  
**[4:46:22]** for my  
**[4:46:23]** case uh so let's go ahead and find the  
**[4:46:26]** filtering great let's see how we can add  
**[4:46:28]** a filter so that we can search through  
**[4:46:31]** our labels for example it tells me to go  
**[4:46:34]** all the way to the top and to add a  
**[4:46:36]** column filters state from react 10c  
**[4:46:39]** table so I found my column dep right  
**[4:46:42]** here and I'm going to add the columns  
**[4:46:44]** filter State like this great after that  
**[4:46:48]** it also tells me to add get filtered row  
**[4:46:50]** model so I'm going to add that after get  
**[4:46:52]** core row model and I'm going to add a  
**[4:46:54]** comma like this great after that it  
**[4:46:57]** tells me to import the button sorry to  
**[4:46:59]** import the input so I'm going to add  
**[4:47:00]** that the place where I imported my  
**[4:47:02]** button it doesn't have to be exactly the  
**[4:47:04]** same so he has a different component  
**[4:47:06]** here but I have my own that's completely  
**[4:47:09]** fine great okay now let's see so I'm  
**[4:47:14]** going to go inside my data table right  
**[4:47:16]** here and let's see so now things are a  
**[4:47:19]** little bit different it seems like he  
**[4:47:21]** has the Sorting here and his react table  
**[4:47:24]** has a lot of more options than mine does  
**[4:47:26]** but that's completely fine that's  
**[4:47:28]** because I missed a couple of steps  
**[4:47:29]** before because I don't need everything  
**[4:47:31]** but it's clearly highlighted what I have  
**[4:47:33]** to add so let's go ahead and let's add  
**[4:47:36]** this so on the top of my data table here  
**[4:47:39]** just above my use react table I'm going  
**[4:47:41]** to add this filter right here and let's  
**[4:47:45]** go ahead and I can modify this I don't  
**[4:47:47]** have to do it the exact same way uh he  
**[4:47:49]** does instead I can add the use state  
**[4:47:52]** from react so let's go ahead and do that  
**[4:47:54]** import use state from react and save  
**[4:47:59]** okay so this is what I added I added a  
**[4:48:01]** column filters and a set column filters  
**[4:48:03]** in a US state column filter State and  
**[4:48:06]** the default value is an empty array okay  
**[4:48:09]** let's see what else I have to do I have  
**[4:48:11]** to add on column filters change to call  
**[4:48:13]** the set column filters which is this  
**[4:48:16]** function right here so I'm going to add  
**[4:48:18]** that uh just after the get uh get  
**[4:48:21]** pagination role model I'm going to add  
**[4:48:23]** it here like that and it also tells me  
**[4:48:26]** to add the get filtered row model so I'm  
**[4:48:28]** going to copy that as well and add it  
**[4:48:30]** after that great and now it also tells  
**[4:48:33]** me to add the column filters to the  
**[4:48:35]** state but I don't have the state well no  
**[4:48:38]** problem we're going to add it ourselves  
**[4:48:40]** state and you can see inside of the  
**[4:48:41]** state he has the Sorting but I'm going  
**[4:48:44]** to add the column filters right here  
**[4:48:46]** because we don't have sorting great and  
**[4:48:50]** last thing we have to do is we have to  
**[4:48:52]** add a input uh inside just above our  
**[4:48:56]** table so our table begins here with the  
**[4:48:58]** rounded MD and border so I'm just going  
**[4:49:00]** to go ahead and I'm going to copy this  
**[4:49:02]** right here and I'm going to paste it  
**[4:49:04]** here like this and I'm just going to  
**[4:49:07]** expand a little bit if you didn't copy  
**[4:49:10]** go go ahead and write this div yourself  
**[4:49:13]** so we have a div with the class name of  
**[4:49:15]** flex items D Center and padding top and  
**[4:49:18]** bottom of four we have an input which  
**[4:49:20]** says filter emails and then it searches  
**[4:49:22]** for emails and searches through those  
**[4:49:25]** values all right let's see how that  
**[4:49:28]** looks like w great one problem here is  
**[4:49:31]** that it says filter emails and if I try  
**[4:49:33]** and search nothing is going on so let's  
**[4:49:36]** see how we can fix that obviously we  
**[4:49:37]** don't have uh emails in our uh form uh  
**[4:49:42]** so let's go ahead and see what we have  
**[4:49:44]** to modify here so I'm going to go ahead  
**[4:49:49]** uh and modify this filter emails and  
**[4:49:51]** this key email to be dynamic so we can  
**[4:49:54]** pass it in our client because we're  
**[4:49:55]** going to reuse the data table many times  
**[4:49:57]** and not always we be be searching by  
**[4:50:00]** email or by name sometimes it's going to  
**[4:50:02]** be label sometimes it's going to be name  
**[4:50:05]** so let's go ahead and do that so in my  
**[4:50:08]** table props belong uh alongside columns  
**[4:50:11]** and data I'm going to add a search key  
**[4:50:14]** like this and I'm also going to add a  
**[4:50:16]** type for this so I'm going to write  
**[4:50:17]** search key to be a type of string like  
**[4:50:21]** this great and now I have this search  
**[4:50:24]** key right here and I'm going to instead  
**[4:50:27]** of writing filter emails emails I'm  
**[4:50:29]** going to write just search so at least  
**[4:50:31]** that can stay the same uh in every  
**[4:50:33]** component that I use a data table and  
**[4:50:35]** then I'm going to replace these  
**[4:50:36]** instances of email with the search key  
**[4:50:40]** like this  
**[4:50:41]** great so let's go ahead and let's see if  
**[4:50:43]** that changed everything anything so  
**[4:50:46]** right now I still think it won't work  
**[4:50:47]** that's because we have not pass the  
**[4:50:49]** search key so let's go ahead and let's  
**[4:50:51]** go into our data table right here sorry  
**[4:50:54]** in our client component here and let's  
**[4:50:56]** add the search  
**[4:50:58]** key to be label for example and let's  
**[4:51:01]** see if that's going to change anything  
**[4:51:03]** so there we go now I can write billboard  
**[4:51:05]** and I can search for my billboard but if  
**[4:51:07]** I do test both of them are visible if I  
**[4:51:09]** type three or only this one is visible  
**[4:51:12]** perfect so that's how you're supposed to  
**[4:51:14]** work with chaten UI right you can see  
**[4:51:17]** how great of a documentation this is now  
**[4:51:20]** and you can continue and add visibility  
**[4:51:22]** and add some row selection you know play  
**[4:51:25]** around and do whatever you want with  
**[4:51:27]** this uh again if you had troubles with  
**[4:51:30]** this or just don't want to follow this  
**[4:51:32]** you can just go ahead and copy the  
**[4:51:33]** entire data table from my uh components  
**[4:51:37]** UI data table right here great and now  
**[4:51:40]** you actually see the power of Shad CN UI  
**[4:51:42]** so this is how you're supposed to build  
**[4:51:44]** your own components you can see that  
**[4:51:46]** nowhere in this example uh was there uh  
**[4:51:49]** an example for the search key thing but  
**[4:51:51]** we added that because we need that for  
**[4:51:53]** our project because that's the way we  
**[4:51:54]** want to reuse uh  
**[4:51:56]** our our data table and that's completely  
**[4:51:59]** fine like there is no wrong or right way  
**[4:52:02]** of doing this sure there might be some  
**[4:52:04]** preferred way but I think this is  
**[4:52:06]** completely fine for our project we added  
**[4:52:08]** a search key label maybe we can re name  
**[4:52:10]** it to filter key because this is called  
**[4:52:13]** filters I don't know but I think this is  
**[4:52:15]** just fine enough great and now what I  
**[4:52:17]** want to add is the cell row action right  
**[4:52:21]** so I want to have a third action right  
**[4:52:24]** here sorry a third row right here which  
**[4:52:26]** is going to have quick actions uh to  
**[4:52:28]** edit these items and to delete them so  
**[4:52:31]** let's go ahead and do that now so you're  
**[4:52:33]** are going to go back in your components  
**[4:52:36]** where you have the client and the column  
**[4:52:38]** and you're going to add a new file  
**[4:52:40]** called cell- action. TSX like this go  
**[4:52:44]** ahead and write export const cell action  
**[4:52:47]** like  
**[4:52:48]** that and just return well nothing for  
**[4:52:52]** now great uh and what I'm going to do  
**[4:52:56]** now well you can return just action  
**[4:52:59]** something like this and now what I want  
**[4:53:02]** you to do is I want you to go back into  
**[4:53:03]** your columns right here and you're going  
**[4:53:06]** to add a third option here called ID  
**[4:53:09]** actions like like that and you're going  
**[4:53:11]** to have a cell which is going to be an  
**[4:53:13]** arrow function like  
**[4:53:16]** this and it's going to return the cell  
**[4:53:19]** action from do/ cell action which we  
**[4:53:24]** just created and now you can see how I  
**[4:53:26]** dynamically render this text action  
**[4:53:28]** through a cell uh Arrow function so we  
**[4:53:31]** are obviously going to turn this into a  
**[4:53:33]** button but before we do that I want to  
**[4:53:36]** give uh some attributes to our cell  
**[4:53:38]** action so we can pass in some prod prop  
**[4:53:40]** s so let's go ahead uh and do that now  
**[4:53:43]** so first thing I want to do is I already  
**[4:53:45]** want to prepare this cell action to be a  
**[4:53:47]** client component and then I'm going to  
**[4:53:49]** write an interface cell action  
**[4:53:53]** props data billboard column and you can  
**[4:53:58]** import that from do/ columns like that  
**[4:54:01]** perfect and then you can go ahead and  
**[4:54:03]** write react.  
**[4:54:06]** FC cell action props like that and  
**[4:54:10]** extract the data inside perfect and then  
**[4:54:13]** go back into columns and what you're  
**[4:54:16]** going to do now is you're going to  
**[4:54:18]** extract the row from this Arrow function  
**[4:54:22]** right here and you're going to pass in  
**[4:54:24]** the data as row. original so this is not  
**[4:54:28]** related to shat cnii this is the 10  
**[4:54:31]** stack react table so this is how we can  
**[4:54:33]** access the original uh object uh that  
**[4:54:37]** this cell is working with and that  
**[4:54:39]** object is this it has an ID label and  
**[4:54:42]** create that perfect so let's go back in  
**[4:54:45]** our cell action and what we are going to  
**[4:54:48]** do now is we are going to create a drop  
**[4:54:51]** down so that we can actually uh see the  
**[4:54:54]** options and I mean actions for this  
**[4:54:57]** Billboards so in order to do that we  
**[4:54:59]** have to add this drop- down menu  
**[4:55:02]** component right here so let's go ahead  
**[4:55:04]** and add that so npx  
**[4:55:06]** shin-i at latest add drop-down menu so  
**[4:55:09]** I'm going to go in my terminal right  
**[4:55:11]** here I will shut down the app and I'm  
**[4:55:13]** going to add this Command right here so  
**[4:55:16]** npx shat cn- UI at latest add drop down  
**[4:55:20]** menu and press enter and just confirm  
**[4:55:24]** with yes and now it's installing the  
**[4:55:27]** drop down menu and after that is done we  
**[4:55:30]** can go ahead and rerun our project so  
**[4:55:33]** mpm runev and I'm going to expand this  
**[4:55:36]** screen right here and I'm going to  
**[4:55:38]** refresh perfect and now we can start  
**[4:55:40]** developing this so instead of rendering  
**[4:55:42]** a div I'm going to render a drop- down  
**[4:55:45]** menu from at/ components slui drop- down  
**[4:55:48]** menu like this and I'm going to separate  
**[4:55:51]** those perfect now inside of the drop-  
**[4:55:53]** down menu I'm going to add a drop- down  
**[4:55:56]** uh menu trigger from at/ components UI  
**[4:56:01]** like this and I'm already going to start  
**[4:56:03]** collapsing it so you can see everything  
**[4:56:05]** that I'm importing we're going to add  
**[4:56:07]** the prop as a child to this inside and  
**[4:56:10]** inside I'm going to add a button from  
**[4:56:12]** add/ components UI button and I'm going  
**[4:56:14]** to move it uh along with the drop down  
**[4:56:17]** menus inside I'm going to add a span  
**[4:56:21]** which is going to say open menu but I'm  
**[4:56:24]** going to give this span a class name of  
**[4:56:26]** Sr only this means it's only going to be  
**[4:56:29]** visible uh in the server s so this is  
**[4:56:32]** going to ensure that it's not going to  
**[4:56:35]** be um it's not going to be visible on  
**[4:56:37]** the  
**[4:56:38]** client also so I just said that it's  
**[4:56:41]** only going to be visible on the server  
**[4:56:42]** no it's going to be visible with screen  
**[4:56:44]** readers my apologies I I accidentally  
**[4:56:47]** said server uh great so it's kind of an  
**[4:56:49]** accessibility feature uh great and after  
**[4:56:52]** that we're going to add the more  
**[4:56:54]** horizontal from Lucid react so just go  
**[4:56:58]** ahead and add that to the top and let's  
**[4:57:01]** go ahead and give this a class name of  
**[4:57:04]** h-4 and  
**[4:57:06]** W-4 like this and now let's add some  
**[4:57:08]** properties to these button so iant is  
**[4:57:10]** going to be ghost and class name is  
**[4:57:13]** going to be  
**[4:57:14]** h-8 w-8 and p- Z like this and there we  
**[4:57:19]** go you can see how now we have the nice  
**[4:57:22]** little uh button right here what we have  
**[4:57:24]** to do now is we have to give it some  
**[4:57:26]** options so just outside the drop down  
**[4:57:28]** menu trigger go ahead and add drop- down  
**[4:57:31]** menu content like this and import that  
**[4:57:36]** uh  
**[4:57:37]** from from the drop- down uh menu right  
**[4:57:41]** here great and go ahead and give it an  
**[4:57:44]** align and like  
**[4:57:47]** this great and now I'm going to add the  
**[4:57:50]** drop down menu label from add/  
**[4:57:53]** components uh dropdown menu I added it  
**[4:57:55]** right here and we can just say actions  
**[4:57:59]** like this there we go you can see now  
**[4:58:01]** when I click I get the label actions and  
**[4:58:04]** below that label I'm going to go ahead  
**[4:58:07]** and actually add my first drop down menu  
**[4:58:09]** item so drop down menu item again from  
**[4:58:12]** add/ components drop down menu make sure  
**[4:58:15]** you did not accidentally import  
**[4:58:17]** something from radic and inside of that  
**[4:58:21]** I'm going to add an edit from Lucid  
**[4:58:23]** react so just go ahead and import that  
**[4:58:25]** icon right here uh it's self closing tag  
**[4:58:29]** and let's give the class name of mr-2  
**[4:58:32]** h-4 and W-4 and I'm just going to say  
**[4:58:36]** update like this so let's see what  
**[4:58:38]** happens there we go I have my update  
**[4:58:40]** action right here perfect and now we can  
**[4:58:43]** go ahead and copy this drop down menu  
**[4:58:45]** item so this one is going to be uh let's  
**[4:58:48]** say copy so again from Lucid react uh  
**[4:58:52]** and we're going to say copy  
**[4:58:55]** ID there we go so now we have the copy  
**[4:58:58]** ID icon here and let's uh copy this one  
**[4:59:01]** more time and this one is going to be  
**[4:59:03]** trash from Lucid react as well and we're  
**[4:59:07]** going to say delete  
**[4:59:10]** like this there we go so we have the  
**[4:59:12]** copy ID update and delete and what we  
**[4:59:15]** have to do now is we have to add well  
**[4:59:18]** the actions for all of these things to  
**[4:59:19]** happen I think the simplest one to do is  
**[4:59:22]** the on copy so let's go ahead and let's  
**[4:59:24]** write our on copy if you remember we  
**[4:59:27]** already did that uh in one component so  
**[4:59:30]** we can go ahead and find that it's  
**[4:59:31]** inside components UI API alert right  
**[4:59:34]** here so just go ahead and copy this on  
**[4:59:37]** copy right here and go back uh into the  
**[4:59:41]** cell action component and you can paste  
**[4:59:43]** that here but this one is going to be a  
**[4:59:45]** little bit different so what I'm going  
**[4:59:47]** to write is the ID which is a type of  
**[4:59:49]** string inside of his parenthesis and  
**[4:59:52]** that's what we're going to write to the  
**[4:59:53]** clipboard and we have to import the  
**[4:59:55]** toast from react hot toast so import  
**[4:59:58]** toast from react. host uh toast like  
**[5:00:02]** that great and now I have this on copy  
**[5:00:05]** right here so what I can do now is add  
**[5:00:08]** an on click to this drop down menu item  
**[5:00:10]** which encapsulates the copy icon and the  
**[5:00:12]** copy ID text and write on  
**[5:00:15]** click open an arrow function and write  
**[5:00:18]** on copy and I'm going to use my prop  
**[5:00:21]** data so I'm going to say data. ID like  
**[5:00:24]** this and let's see if that worked so  
**[5:00:27]** copy ID it says oh it says API route  
**[5:00:30]** copy the clipboard because I did not  
**[5:00:31]** change it here so let's just modify this  
**[5:00:34]** to um billboard ID copy the clipboard  
**[5:00:39]** like this so when I click now there we  
**[5:00:42]** go billboard ID copy the clipboard and  
**[5:00:44]** if I paste you can see my ID is right  
**[5:00:47]** here perfect that's what we want the  
**[5:00:49]** reason search is not working for this is  
**[5:00:50]** because we targeted it to label so don't  
**[5:00:53]** be surprised we can only do the label  
**[5:00:55]** thing here great now let's go ahead and  
**[5:00:58]** let's add our update I think that's the  
**[5:01:00]** second simplest thing we can do because  
**[5:01:02]** all we have to do is we have to redirect  
**[5:01:05]** to this exact form the same form we  
**[5:01:07]** click for new but instead of Slash new  
**[5:01:10]** we have to actually pass in the ID so  
**[5:01:13]** for that what I'm going to do is I'm  
**[5:01:14]** going to find this drop down menu item  
**[5:01:16]** and before I do anything I'm just going  
**[5:01:17]** to add the router so const router is  
**[5:01:19]** equal use router from next SL navigation  
**[5:01:23]** and I imported that right here and I'm  
**[5:01:25]** going to move it to the top great now  
**[5:01:28]** I'm going to use this router  
**[5:01:30]** here and inside the edit I'm going to  
**[5:01:32]** add on click right here an arrow  
**[5:01:35]** function and I'm going to paste the  
**[5:01:38]** router so router  
**[5:01:40]** push I'm going to open the back TI slash  
**[5:01:44]** and we also need the params I forgot  
**[5:01:46]** about that so let's go ahead and add  
**[5:01:47]** that con params is equal to use params  
**[5:01:50]** from next SL navigation make sure you  
**[5:01:52]** have it great and now I'm just going to  
**[5:01:55]** add param that store ID like this slash  
**[5:01:59]** Billboards and what I have to do then is  
**[5:02:02]** go another  
**[5:02:04]** slash let me just expand this so another  
**[5:02:07]** slash open a special object data . ID  
**[5:02:11]** like this perfect let's see if that  
**[5:02:14]** works now so I'm going to go here I'm  
**[5:02:15]** going to refresh and let's see we have  
**[5:02:18]** this test let's go ahead if I click  
**[5:02:20]** update will this work it does it  
**[5:02:22]** redirects me to that exact thing so I'm  
**[5:02:25]** just going to call this updated and  
**[5:02:26]** click save changes right here and there  
**[5:02:29]** we go now it's updated and if I search  
**[5:02:32]** you can see it says updated and if a  
**[5:02:34]** search test only this one is available  
**[5:02:36]** perfect and last thing we have to enable  
**[5:02:39]** is the delete so for that we can  
**[5:02:42]** actually go in our billboard ID inside  
**[5:02:46]** our components inside the billboard form  
**[5:02:49]** and what I want you to do is I want you  
**[5:02:51]** to copy this on delete function right  
**[5:02:55]** here because it's exactly the same as we  
**[5:02:57]** need it great and go back into your cell  
**[5:03:00]** action now and just add that right  
**[5:03:04]** here so on delete right here and let's  
**[5:03:09]** go ahead and let's add these states that  
**[5:03:11]** we obviously need so const loading set  
**[5:03:15]** loading use state from react so I  
**[5:03:19]** imported a use state from react right  
**[5:03:21]** here and I'm going to move it to the top  
**[5:03:24]** let's see what else do we need we need  
**[5:03:25]** set open because we are also going to  
**[5:03:27]** have the confirmation model so const  
**[5:03:29]** open set open is equal to use State like  
**[5:03:33]** this we need axio so let's go ahead and  
**[5:03:36]** import axio  
**[5:03:42]** let's see what else we need so set  
**[5:03:44]** loading okay let's give the default  
**[5:03:46]** value to false and default value to  
**[5:03:48]** false like that the API route is correct  
**[5:03:53]** the error is correct and the toast.  
**[5:03:55]** success is correct as well and what we  
**[5:03:58]** have to do now is we have to wrap this  
**[5:04:00]** entire drop down menu in a fragment so  
**[5:04:02]** we can safely add the Alert model here  
**[5:04:04]** so let's go ahead and encapsulate this  
**[5:04:06]** entire thing in a fragment like this and  
**[5:04:10]** let's go ahead and let's add the AL  
**[5:04:12]** Alert model so Alert model from add/  
**[5:04:15]** components model Alert model so this is  
**[5:04:18]** where I imported that so import Alert  
**[5:04:20]** model from at/ components models Alert  
**[5:04:23]** model perfect and now inside I'm just  
**[5:04:27]** going to fill that uh with the necessary  
**[5:04:29]** props so the is open is going to be  
**[5:04:32]** controlled by open the onclose is going  
**[5:04:35]** to be an arrow function which calls set  
**[5:04:37]** open to be false  
**[5:04:40]** and on confirm is going to be on  
**[5:04:42]** delete and loading is going to be  
**[5:04:45]** loading like this perfect let's see if  
**[5:04:48]** that works now so now this is a very  
**[5:04:50]** cool thing because I can trigger the oh  
**[5:04:52]** I cannot so let's see what I have to do  
**[5:04:54]** first yes I did not add any action to  
**[5:04:56]** the drop- down menu item which holds the  
**[5:04:58]** delete so all we have to do here is open  
**[5:05:01]** the model so on click Arrow function set  
**[5:05:04]** open to True like this let's try now so  
**[5:05:08]** now I'm going to click delete and there  
**[5:05:10]** we go it acts is we are sure I'm going  
**[5:05:13]** to click continue and there we go the  
**[5:05:15]** billboard has been deleted and let's see  
**[5:05:17]** what happened okay so we got to redirect  
**[5:05:19]** all the way back to our store let's see  
**[5:05:21]** if that is exactly what we want well no  
**[5:05:23]** it's not what we want in fact uh we  
**[5:05:25]** don't need any kind of redirect in this  
**[5:05:28]** one uh I just want to confirm that let's  
**[5:05:30]** see yes we don't need any redirect here  
**[5:05:33]** uh so let me try this again so I'm just  
**[5:05:36]** going to refresh oh looks like it was  
**[5:05:38]** not deleted so let's see what's going on  
**[5:05:41]** with  
**[5:05:42]** that well what happened the reason it  
**[5:05:45]** was not deleted is because uh right here  
**[5:05:48]** I'm using par. billboard ID when in fact  
**[5:05:51]** I should be using data. ID like this  
**[5:05:55]** because this is this cell action it's  
**[5:05:58]** not inside the billboard ID this is  
**[5:06:01]** inside this client where we load all of  
**[5:06:04]** the Billboards not individual one my  
**[5:06:07]** mistake so the on delete function inside  
**[5:06:09]** the cell action is pretty much the same  
**[5:06:12]** as the one in the billboard form but the  
**[5:06:14]** one in the billboard form uses the  
**[5:06:16]** params to get the ID and it also  
**[5:06:20]** redirects but in fact uh I don't think  
**[5:06:23]** this one has to redirect to slash it can  
**[5:06:25]** redirect to a different route so what I  
**[5:06:28]** want you to do is I want you to go back  
**[5:06:31]** into the uh billboard form right here so  
**[5:06:35]** I'm inside find the on Delite and modify  
**[5:06:38]** this router. p to be a little bit  
**[5:06:40]** different so instead of going to slash  
**[5:06:43]** I'm going to open backck and I'm going  
**[5:06:44]** to write perm. store ID slash Billboards  
**[5:06:50]** like this perfect so now let's try both  
**[5:06:53]** of those things if I delete through my  
**[5:06:56]** dashboard I think it should just go away  
**[5:06:59]** there we go but if I click update in  
**[5:07:02]** this one and try to delete through here  
**[5:07:05]** it should redirect me back here there we  
**[5:07:08]** go that's exactly what I want and we  
**[5:07:10]** successfully finished our Billboards  
**[5:07:12]** let's go ahead and play around and add a  
**[5:07:15]** new one so I'm going to upload an image  
**[5:07:17]** here like this and I'm going to click  
**[5:07:20]** done and I'm going to click create right  
**[5:07:23]** here let's see if everything works there  
**[5:07:25]** we go this is it that's all we need and  
**[5:07:28]** I just want to remove this line right  
**[5:07:30]** here from my form so I'm back in my  
**[5:07:32]** billboard form I'm going to go all the  
**[5:07:34]** way down and I'm just going to remove  
**[5:07:36]** the separator and let's see if we need  
**[5:07:39]** that either way we do need it okay this  
**[5:07:41]** is good enough for now uh what we're  
**[5:07:44]** going to do now is we're going to reuse  
**[5:07:46]** we're going to do a similar thing that  
**[5:07:48]** we did in the settings so we're going to  
**[5:07:49]** add this uh API alert but we are going  
**[5:07:53]** to create a reusable way because we're  
**[5:07:55]** going to add many routes available for  
**[5:07:57]** the Billboards and then we're going to  
**[5:07:59]** reuse that for all other entities in the  
**[5:08:02]** project so let's go and I'm going to  
**[5:08:05]** close everything here I'm going to go in  
**[5:08:07]** my components and inside UI I'm going to  
**[5:08:10]** create a new file called API dl. TSX  
**[5:08:15]** like this and let's go export const API  
**[5:08:18]** list like this and let's just return a  
**[5:08:21]** div API list like this let's imediately  
**[5:08:25]** mark this as use client and now I'm  
**[5:08:29]** going to go back uh in my app folder  
**[5:08:33]** dashboard routes billboard components  
**[5:08:36]** client and just below uh this just below  
**[5:08:41]** this data table right here I'm going to  
**[5:08:44]** go ahead and add a new heading so  
**[5:08:47]** heading we already have that imported  
**[5:08:50]** I'm going to give it a title of API and  
**[5:08:53]** a description of API calls for  
**[5:08:57]** Billboards so let's see how that looks  
**[5:08:59]** looks great and below that I'm going to  
**[5:09:02]** add a another separator we already have  
**[5:09:05]** that imported and inside I'm going to  
**[5:09:07]** add the API list component from at/  
**[5:09:10]** components UI API list which we uh just  
**[5:09:13]** created so let's just import that at the  
**[5:09:16]** top  
**[5:09:18]** import  
**[5:09:20]** whoops API list from at/ components slui  
**[5:09:25]** API list not API alert but API list and  
**[5:09:30]** now it just renders the API list so  
**[5:09:32]** let's go back inside and let's actually  
**[5:09:35]** um let's actually develop this component  
**[5:09:38]** so first let's create an interface for  
**[5:09:40]** it interface API list props like this we  
**[5:09:44]** need the entity name which is a string  
**[5:09:47]** and the  
**[5:09:49]** entity ID name which is also a string  
**[5:09:54]** and let's just go ahead and add that so  
**[5:09:56]** react.  
**[5:09:58]** FC API list props like that and let's  
**[5:10:02]** extract The Entity uh entity name and  
**[5:10:05]** entity ID name like that great now let's  
**[5:10:09]** add the params so const params from use  
**[5:10:12]** params from next navigation and con  
**[5:10:15]** router use router from next navigation  
**[5:10:19]** as well and uh sorry not router my  
**[5:10:22]** apologies we do not need a router we  
**[5:10:24]** need the origin so const origin from  
**[5:10:27]** that hook we created use origin from add  
**[5:10:30]** hooks use origin like that and now we  
**[5:10:33]** can use those two to create our base URL  
**[5:10:37]** so const base URL is going to be equal  
**[5:10:40]** btic origin like that slabi  
**[5:10:46]** slams. store ID like this perfect and  
**[5:10:51]** what I'm going to do here is instead of  
**[5:10:53]** the div I'm going to do a fragment and  
**[5:10:56]** I'm going to add the API  
**[5:10:58]** alert we can import API alert from our  
**[5:11:02]** components so go ahead and add API alert  
**[5:11:04]** from do/ API alert but you know I'm  
**[5:11:07]** going to modify that to the decorator  
**[5:11:10]** and I'm going to give this a title of  
**[5:11:13]** get and I'm going to give it a variant  
**[5:11:15]** of public like this uh I'm just going to  
**[5:11:19]** collapse because we're going to have a  
**[5:11:21]** lot of this  
**[5:11:23]** options like this and I'm going to have  
**[5:11:26]** the description to be dynamic so it's  
**[5:11:29]** going to be uh base  
**[5:11:33]** URL  
**[5:11:35]** slash entity name like this so now we  
**[5:11:40]** have slash undefined that's because in  
**[5:11:43]** my client where I added the API list I  
**[5:11:46]** did not add the entity name for this so  
**[5:11:48]** let's go ahead and say entity name to be  
**[5:11:52]** Billboards and entity ID name to be  
**[5:11:57]** billboard ID like this and there we go  
**[5:12:00]** now you can see it generated the get  
**[5:12:02]** route for this Billboards right here so  
**[5:12:06]** let's go ahead and duplicate this API  
**[5:12:08]** alert for other routes I'm going to  
**[5:12:11]** duplicate it again this one is going to  
**[5:12:13]** be get again but this one is going to be  
**[5:12:16]** for an individual entity name so I'm  
**[5:12:18]** going to add another slash here and be  
**[5:12:21]** careful now I'm going to add uh this  
**[5:12:24]** curly brackets but without the dollar  
**[5:12:26]** sign so I actually I literally want the  
**[5:12:29]** these brackets to show inside and then  
**[5:12:31]** I'm going to do this special object with  
**[5:12:33]** the brackets inside and write entity ID  
**[5:12:37]** name like this so you can see how now I  
**[5:12:40]** show you how to get the individual  
**[5:12:42]** billboard using this curly brackets  
**[5:12:45]** billboard ID because I I don't know what  
**[5:12:47]** you want to put here but I want to show  
**[5:12:49]** you that that's what you have to put if  
**[5:12:51]** you want to see the individual billboard  
**[5:12:54]** great and now let's go ahead and let's  
**[5:12:58]** duplicate this again and this route is  
**[5:13:00]** going to be our post route and the  
**[5:13:03]** variant for this is actually going to be  
**[5:13:05]** admin because only admins will be able  
**[5:13:07]** to post new rout through the API so the  
**[5:13:11]** description for that is not going to  
**[5:13:13]** have this entity name it's going to be  
**[5:13:15]** the same as the get all uh Billboards  
**[5:13:19]** great so now I'm going to copy this one  
**[5:13:22]** with the entity ID name again and I'm  
**[5:13:24]** going to paste it below I'm just going  
**[5:13:26]** to fix the formatting a little bit this  
**[5:13:29]** one is going to be patch and it's also  
**[5:13:31]** going to be admin and you can see how  
**[5:13:34]** that looks so the same as this get it  
**[5:13:37]** looks the same but it is a patch route  
**[5:13:40]** and I'm going to copy one more time the  
**[5:13:43]** last one is going to be delete and it's  
**[5:13:45]** the same perfect so that's exactly what  
**[5:13:48]** we want and you can see how cool this is  
**[5:13:51]** because we are no longer going to write  
**[5:13:53]** this anywhere in fact all we have to do  
**[5:13:55]** is add this to our client and we're  
**[5:13:58]** going to reuse this API list for  
**[5:14:00]** products and for categories and you can  
**[5:14:03]** see how it's going to generate these  
**[5:14:05]** routes right here so I want to play  
**[5:14:07]** around and I want to test something so  
**[5:14:09]** let's see if this copying thing is  
**[5:14:11]** working well we already confirmed that  
**[5:14:12]** it is I'm going to click copy here and  
**[5:14:14]** I'm going to go in a new tab and paste  
**[5:14:16]** it and let's see if that's going to work  
**[5:14:19]** uh so there we go you can see I have an  
**[5:14:21]** array uh of items right here but I'm  
**[5:14:23]** just going to quickly install an  
**[5:14:24]** extension so you can see this a bit  
**[5:14:26]** better there we go so I just installed  
**[5:14:28]** this extension so what I did was I  
**[5:14:30]** copied this Billboards right here and I  
**[5:14:33]** pasted it and you can see how I have an  
**[5:14:34]** array of my Billboards and now I can go  
**[5:14:37]** ahead and copy this individual IDE  
**[5:14:39]** and go to slash and I'm going to get not  
**[5:14:43]** an array but only that single ID so you  
**[5:14:46]** can see how useful this is going to be  
**[5:14:48]** for our front end because if you just  
**[5:14:50]** want to load all of your Billboards in  
**[5:14:51]** one place for any reason just click copy  
**[5:14:54]** and paste it in your front end want to  
**[5:14:56]** get individual ID just click copy want  
**[5:14:58]** to play around in Postman or maybe  
**[5:15:00]** create some forms just go ahead and copy  
**[5:15:03]** this ones but I give you an alert that  
**[5:15:05]** this is admin so you are going to have  
**[5:15:07]** to add authentication C or jvd whatever  
**[5:15:10]** is the way clerk works perfect uh one  
**[5:15:14]** more thing that I want to do is if you  
**[5:15:16]** go ahead and try running this in  
**[5:15:18]** incognito mode I'm pretty sure it's not  
**[5:15:20]** going to work so I'm just going to pause  
**[5:15:21]** the video for a second and prepare that  
**[5:15:23]** to demonstrate something so when I copy  
**[5:15:26]** this Billboards right here and paste it  
**[5:15:28]** in my Chrome uh it's working but what if  
**[5:15:32]** I am not authenticated that's what I'm  
**[5:15:35]** interested in because our front end is  
**[5:15:37]** not going to have to be authen indicated  
**[5:15:39]** to load our Billboards and our  
**[5:15:41]** categories and our products so I have  
**[5:15:43]** prepared here uh insomnia so which is  
**[5:15:46]** kind of like a postman to test routes so  
**[5:15:49]** let's try and send here look at this I  
**[5:15:51]** get 401 unauthorized this is not good  
**[5:15:55]** because I want my public route to  
**[5:15:57]** actually be public but right now I can  
**[5:16:00]** only use the Local Host in the browser  
**[5:16:02]** that I'm authenticated in right here so  
**[5:16:05]** this is obviously not good there is  
**[5:16:07]** something we have to do  
**[5:16:09]** uh before we can do that and for that we  
**[5:16:12]** have to go in our middleware so go ahead  
**[5:16:15]** and find the middleware dots right here  
**[5:16:18]** go ahead and extend it and write public  
**[5:16:21]** routes like this open an array SL API  
**[5:16:25]** slash path asteris like this there we go  
**[5:16:31]** and now let's see if anything has  
**[5:16:34]** changed there we go now I have 200  
**[5:16:38]** because my AP routes are now not  
**[5:16:40]** authorized so what does that mean does  
**[5:16:42]** that mean that every single route is now  
**[5:16:45]** available to public well remember when  
**[5:16:47]** we build our routes every place where we  
**[5:16:51]** want to create something or patch or  
**[5:16:53]** delete we manually use clerk using user  
**[5:16:57]** ID and in some places we go even further  
**[5:17:01]** and we actually confirm the uh not only  
**[5:17:05]** the authentication but also the  
**[5:17:07]** authorization so you don't have to worry  
**[5:17:09]** the only routes which are going to be  
**[5:17:11]** public are the get routes which is  
**[5:17:14]** exactly what you need for this project  
**[5:17:16]** so that's how we ensured that now uh our  
**[5:17:20]** public routes are actually public and we  
**[5:17:22]** can test with this one as well so I'm  
**[5:17:24]** just going to copy this individual ID  
**[5:17:26]** and see if I add that to the end of  
**[5:17:29]** these Billboards right here and click  
**[5:17:31]** Send there we go that works as well  
**[5:17:34]** perfect you finished an extremely  
**[5:17:36]** important part of the tutorial if  
**[5:17:38]** anything here here is not working it's  
**[5:17:40]** quite important that you try to resolve  
**[5:17:43]** it before you go any further because the  
**[5:17:45]** way I'm going to develop uh the next  
**[5:17:48]** which the next entity which is the  
**[5:17:49]** category I'm just going to copy  
**[5:17:51]** everything from the Billboards because  
**[5:17:53]** it doesn't make sense to uh manually  
**[5:17:55]** write everything again right we can  
**[5:17:57]** reuse a lot of this logic right here so  
**[5:18:00]** please ensure that your uh update is  
**[5:18:03]** working that your delete is working that  
**[5:18:04]** your copy is working that your form is  
**[5:18:07]** working that uh your image upload is  
**[5:18:09]** working all of those things because we  
**[5:18:11]** are just going to reuse that great great  
**[5:18:14]** great job so  
**[5:18:15]** far what we are going to add next is the  
**[5:18:18]** category entity so to begin we have to  
**[5:18:22]** head into our Prisma so let's go ahead  
**[5:18:25]** and let's go into schema. Prisma right  
**[5:18:27]** here and what we're going to build is  
**[5:18:29]** the category model so let's go ahead and  
**[5:18:31]** write model  
**[5:18:33]** category right here and let's give it an  
**[5:18:36]** ID which is a string and and it's it  
**[5:18:39]** give it a decorator of ID and a default  
**[5:18:42]** value of uu ID like that after that  
**[5:18:46]** let's give it a store ID which is a  
**[5:18:48]** string and let's give it a  
**[5:18:51]** store store like this and we also have  
**[5:18:56]** to define the relation so go ahead and  
**[5:18:57]** write add  
**[5:18:59]** relation store to category like this  
**[5:19:05]** Fields store ID I'm going to to expand  
**[5:19:09]** my code here so we have store ID and we  
**[5:19:13]** have  
**[5:19:13]** references ID as well and now we have an  
**[5:19:16]** error because we have this relation here  
**[5:19:19]** but we don't have it in the store so the  
**[5:19:21]** same thing that happened with the  
**[5:19:23]** billboard so let's go ahead and write  
**[5:19:27]** categories  
**[5:19:30]** category and let's add a  
**[5:19:33]** relation store to category like this and  
**[5:19:37]** then we can go back and and you can see  
**[5:19:39]** the error is gone but we do have a  
**[5:19:41]** warning and you already know how we  
**[5:19:43]** going to fix it with this Index right  
**[5:19:45]** here but for now let's continue  
**[5:19:47]** developing so besides that it's also  
**[5:19:49]** going to have a  
**[5:19:52]** billboard ID like this which is going to  
**[5:19:55]** be a string and it's also going to have  
**[5:19:58]** a billboard relation so go ahead and  
**[5:20:00]** write billboard model at relation and  
**[5:20:04]** it's going to have uh well we're not  
**[5:20:06]** going to Define it in instead we're  
**[5:20:07]** going to write field  
**[5:20:12]** billboard ID like that and references ID  
**[5:20:17]** like this and now we have an error again  
**[5:20:20]** because we don't have an equal relation  
**[5:20:22]** in the billboard so let's go ahead just  
**[5:20:24]** below image URL and add  
**[5:20:27]** categories category model and give it an  
**[5:20:31]** array like this great and now that that  
**[5:20:34]** is done let's give this a name which is  
**[5:20:36]** a string and let's give give it created  
**[5:20:39]** at which is date  
**[5:20:42]** time default is now and updated at which  
**[5:20:48]** is date time and uses The Decorator  
**[5:20:51]** updated at like this and now let's go  
**[5:20:53]** ahead and add add at index open an array  
**[5:20:57]** store ID and add at index open an array  
**[5:21:03]** billboard ID like this perfect and now  
**[5:21:06]** that that is done what we have to do do  
**[5:21:08]** is we have to regenerate our Prisma and  
**[5:21:11]** push it to the database so let's go and  
**[5:21:13]** shut down your application and run npx  
**[5:21:16]** Prisma  
**[5:21:18]** generate there we go and now run npx  
**[5:21:20]** Prisma DB push and press enter and wait  
**[5:21:25]** a couple of seconds and let's see if  
**[5:21:27]** everything will be successful it is and  
**[5:21:29]** now you can go ahead and npm run devb  
**[5:21:32]** again and just refresh your page great  
**[5:21:35]** so we successfully uh added the  
**[5:21:38]** categories now we connected it to the  
**[5:21:40]** store with a store to category relation  
**[5:21:43]** and we connected it to the billboard  
**[5:21:45]** like this great and now let's go ahead  
**[5:21:49]** and let's add the navigation for our  
**[5:21:52]** categories for that we have to go back  
**[5:21:54]** in our main navigation right here and  
**[5:21:58]** after Billboards I'm going to copy this  
**[5:22:00]** and I'm going to change this URLs to  
**[5:22:03]** categories like that and the label is  
**[5:22:05]** going to be categories as well and if I  
**[5:22:09]** click here now I'm going to get a 404  
**[5:22:13]** because it does not exist so the first  
**[5:22:16]** thing I'm going to do is I'm going to  
**[5:22:18]** reuse the entire billboard uh client and  
**[5:22:21]** form everything because it's going to be  
**[5:22:23]** pretty similar the only thing that's  
**[5:22:25]** going to be different uh is the search  
**[5:22:27]** key in the data table uh we're going to  
**[5:22:30]** have some different options and we're  
**[5:22:32]** going to have a relation with the  
**[5:22:33]** billboard in D form so let's go ahead  
**[5:22:38]** and let's go into our app folder into  
**[5:22:40]** dashboard right here into store ID  
**[5:22:43]** inside routes you can go ahead and copy  
**[5:22:45]** the Billboards and past it into routes  
**[5:22:47]** and I you'll have Billboards Billboards  
**[5:22:49]** copy and settings rename this Billboards  
**[5:22:52]** to categories like this and now if you  
**[5:22:55]** click on categories you're going to get  
**[5:22:58]** well the same view as Billboards but  
**[5:23:01]** it's not going to be a 404 error so now  
**[5:23:05]** we are slowly going to go uh through  
**[5:23:08]** this categories right here uh and modify  
**[5:23:11]** what needs to be modified so let's first  
**[5:23:13]** go into page. TSX and let's rename this  
**[5:23:16]** page uh to categories page so categories  
**[5:23:20]** page like this and let's go all the way  
**[5:23:23]** down and fix the default export great  
**[5:23:27]** next thing that I want to change is  
**[5:23:29]** instead of loading this Billboards I  
**[5:23:31]** want to load categories so instead of  
**[5:23:33]** billboards it's going to be categories  
**[5:23:36]** like this and await Prisma DB do  
**[5:23:39]** category instead of billboard and  
**[5:23:43]** instead of using formatted Billboards  
**[5:23:45]** we're going to use formed  
**[5:23:48]** categories like this and instead of  
**[5:23:51]** using Billboards do map it's going to be  
**[5:23:53]** this categories right here and we're  
**[5:23:57]** going to pass them to the data right  
**[5:23:59]** here and now we have some more errors so  
**[5:24:01]** let's go ahead and resolve those so the  
**[5:24:04]** ID can stay the same but label is going  
**[5:24:06]** to be name so name is going to be mapped  
**[5:24:09]** to item. name and we're also going to  
**[5:24:12]** have a billboard label which is going to  
**[5:24:15]** be item.  
**[5:24:17]** billboard. label whoops my uh  
**[5:24:20]** intelligence autocom completed to  
**[5:24:21]** billboard ID that's not what I want I  
**[5:24:23]** want billboard. label and now I have an  
**[5:24:26]** er error that billboard doesn't exist on  
**[5:24:29]** the categories uh on the categories  
**[5:24:31]** object and that is true unless I add  
**[5:24:36]** include and pop poate the billboard so  
**[5:24:39]** billboard true so I'm going to populate  
**[5:24:42]** the relation that category has with the  
**[5:24:45]** billboard because when we create our  
**[5:24:47]** category we're going to select which  
**[5:24:49]** billboard we want to use and that way  
**[5:24:51]** I'm going to have that object inside and  
**[5:24:53]** you can see how the error went away  
**[5:24:56]** great uh and now let's just add a comma  
**[5:24:59]** here so created ad can stay the same and  
**[5:25:02]** you can see here we have an error  
**[5:25:03]** because billboard column expects some  
**[5:25:06]** different data from what is said right  
**[5:25:09]** here so let's go ahead and let's resolve  
**[5:25:11]** those  
**[5:25:12]** columns I'm going to go ahead in my  
**[5:25:14]** components inside the categories of  
**[5:25:16]** course and this still says billboard ID  
**[5:25:19]** don't worry we're going to rename that  
**[5:25:20]** later for now just go into columns and  
**[5:25:23]** instead of billboard column name it  
**[5:25:25]** category  
**[5:25:28]** column like this and instead of ID and  
**[5:25:31]** and sorry instead of label is going to  
**[5:25:33]** have name and it's also going to have  
**[5:25:36]** billboard label like this so now let's  
**[5:25:39]** go ahead and change the accessor key the  
**[5:25:41]** name and the header the name let's  
**[5:25:44]** change this accessor key uh to billboard  
**[5:25:48]** and this header to billboard like  
**[5:25:53]** that and we're going to add a cell here  
**[5:25:56]** which is going to extract the row in  
**[5:25:59]** this parameter and we're going to return  
**[5:26:02]** row. original. billboard label like this  
**[5:26:07]** great and we're also going to have the  
**[5:26:10]** created ad so you can just add this name  
**[5:26:13]** it created ad and header is date like  
**[5:26:17]** this and now that we renamed the  
**[5:26:19]** category column we have to go back into  
**[5:26:21]** page. TSX inside of our categories and  
**[5:26:25]** we have to reame this to category column  
**[5:26:29]** as well and there we go now the errors  
**[5:26:31]** went away so now let's go ahead and  
**[5:26:35]** let's actually change our client  
**[5:26:37]** component here so go inside this client.  
**[5:26:40]** vsx right here and first replace this  
**[5:26:43]** invalid import so it's no longer  
**[5:26:44]** billboard column it is now category  
**[5:26:48]** column like this and it's no longer  
**[5:26:51]** called billboard client so go ahead and  
**[5:26:53]** replace all instances of that in my case  
**[5:26:56]** it's this tree it's going to be category  
**[5:26:59]** PL like this and now that we renamed  
**[5:27:02]** this we have to go back in our page. TSX  
**[5:27:06]** and replace this UT of board client and  
**[5:27:09]** this usage of billboard client here with  
**[5:27:11]** category  
**[5:27:13]** client like this and now the errors are  
**[5:27:16]** gone let's go back in our client. DSX to  
**[5:27:20]** see what else we have to change so  
**[5:27:22]** instead of staying Billboards we want it  
**[5:27:24]** to say  
**[5:27:27]** categories like this great now it says  
**[5:27:30]** categories and instead of manage  
**[5:27:31]** Billboards is going to be manage uh  
**[5:27:35]** categories great now the add new button  
**[5:27:39]** is not going to redirect to store id/  
**[5:27:41]** Billboards but slash categories like  
**[5:27:45]** this great and now the API calls for  
**[5:27:49]** Billboards are not going to be for  
**[5:27:50]** Billboards but for  
**[5:27:52]** categories and same thing for entity  
**[5:27:54]** name is going to be categories and  
**[5:27:57]** entity ID name is going to be category  
**[5:28:00]** ID so you might be thinking why did I  
**[5:28:02]** copy all of these files and why just not  
**[5:28:04]** create a completely smart component  
**[5:28:07]** custom component component so I can just  
**[5:28:09]** pass in the keys and they are magically  
**[5:28:12]** going to rename all of this for me well  
**[5:28:14]** if you want to at the end of the project  
**[5:28:15]** you can experiment and create that but  
**[5:28:18]** my concern is that this individual uh  
**[5:28:21]** entities like category and product and  
**[5:28:23]** filters and the end and billboards are  
**[5:28:25]** just similar but also different and in  
**[5:28:29]** my opinion it's just not worth it to try  
**[5:28:32]** and create a super smart component which  
**[5:28:35]** is going to be able to handle all types  
**[5:28:37]** of entities we have in our project  
**[5:28:40]** sometimes I like to repeat myself  
**[5:28:42]** because honestly I think it's less  
**[5:28:44]** confusing than having a huge component  
**[5:28:47]** which can handle absolutely everything  
**[5:28:49]** if you think it's better feel free to do  
**[5:28:51]** that uh but I highly suggest you follow  
**[5:28:53]** the tutorial uh to the end and then go  
**[5:28:57]** ahead and try and experiment try and  
**[5:28:58]** reuse as many things as you want if you  
**[5:29:00]** don't like repeating yourself I  
**[5:29:02]** personally think it's fine but of course  
**[5:29:04]** it's your code and you can do whatever  
**[5:29:06]** you want I I'm not right uh I this is  
**[5:29:09]** just the way I like to do things uh  
**[5:29:11]** great so we have that now and what we  
**[5:29:15]** have to change in this data table here  
**[5:29:17]** is the search key so we won't be using  
**[5:29:18]** the label instead we'll be using the  
**[5:29:20]** name because we don't have the label in  
**[5:29:22]** the categories if you remember in my  
**[5:29:25]** schema. Prisma we only have the name and  
**[5:29:28]** that's what we're going to use to search  
**[5:29:29]** using the data table in the client  
**[5:29:32]** component uh great and you can see okay  
**[5:29:34]** we have the routes here none of these  
**[5:29:36]** routes are working of course because we  
**[5:29:37]** have not created the API for this at all  
**[5:29:40]** so now let's go ahead uh and let's  
**[5:29:42]** actually create this uh uh a form so  
**[5:29:47]** inside billboard ID I'm going to rename  
**[5:29:50]** this to be category  
**[5:29:53]** ID like that and I'm going to go inside  
**[5:29:57]** page. TSX and let's see what we have to  
**[5:30:00]** change here so inside this page let's  
**[5:30:03]** rename the page to category page like  
**[5:30:06]** that instead of having billboard ID  
**[5:30:08]** we're going to have category ID instead  
**[5:30:11]** of using prism db. billboard we're going  
**[5:30:13]** to use pris db. category and instead of  
**[5:30:17]** the constant being billboard it's going  
**[5:30:19]** to be  
**[5:30:21]** category and that's what we're going to  
**[5:30:23]** pass to the initial data and of course  
**[5:30:25]** this is going to uh throw a couple of  
**[5:30:29]** Errors uh and what I want to do now is I  
**[5:30:32]** want to go inside this billboard form  
**[5:30:34]** and I want to modify that so go inside  
**[5:30:37]** component and what we are going to do is  
**[5:30:40]** we're going to rename the billboard form  
**[5:30:43]** to be category form like that so let's  
**[5:30:46]** immediately go back to page. TSX and fix  
**[5:30:49]** this so just save this like this and you  
**[5:30:52]** can already rename this to category form  
**[5:30:54]** if you want but I'm going to first do  
**[5:30:56]** that inside the actual category form  
**[5:30:58]** component so what I'm going to do right  
**[5:31:01]** here is I'm going to find all instances  
**[5:31:04]** of billboard form so 1 2 3  
**[5:31:08]** four 6 and seven and I think that's it  
**[5:31:13]** so I'm going to replace all of those  
**[5:31:15]** with category  
**[5:31:18]** form like that so I replace the category  
**[5:31:21]** form values category form props category  
**[5:31:24]** form props here I named the component  
**[5:31:25]** category form here again category form  
**[5:31:28]** values here and here and that's it and  
**[5:31:32]** now I can go back to page. DSX and I'm  
**[5:31:35]** going to rename it here as well so  
**[5:31:37]** category form like that and now we have  
**[5:31:40]** the error because the initial data in my  
**[5:31:43]** category form is still a billboard so  
**[5:31:46]** let's go ahead and let's change that to  
**[5:31:49]** category and you can import that from  
**[5:31:51]** Prisma client and then you can remove  
**[5:31:53]** the billboard from here  
**[5:31:55]** perfect and now what we're going to have  
**[5:31:58]** to do is we're going to have to modify  
**[5:32:00]** our form schema so it's no longer going  
**[5:32:02]** to take label instead it's going to take  
**[5:32:05]** a name and it's going to take a  
**[5:32:08]** billboard ID like this so I'm going to  
**[5:32:11]** save that now and let's actually go  
**[5:32:14]** ahead and let's try and click add new  
**[5:32:15]** here to see uh if that works okay so it  
**[5:32:18]** redirects us to/ categories SL new but  
**[5:32:21]** it still says create a billboard don't  
**[5:32:23]** for you we're going to change that now  
**[5:32:25]** so let's do that we have this Dynamic  
**[5:32:27]** titles descriptions toast messages and  
**[5:32:29]** actions so I'm going to replace all  
**[5:32:31]** instances of billboard to category and  
**[5:32:34]** then I'm going to do the same  
**[5:32:36]** here there we go we go now it's all  
**[5:32:39]** about a category perfect and now that  
**[5:32:42]** I've changed this form schema I also  
**[5:32:44]** have to change the default values so  
**[5:32:46]** it's going to be name and it's going to  
**[5:32:49]** be billboard ID like this great so now  
**[5:32:54]** that I have that let's go ahead and  
**[5:32:57]** let's modify uh our inputs in this form  
**[5:33:01]** we are not going to need the image  
**[5:33:03]** upload so we can entirely remove this  
**[5:33:05]** form field for the image URL like this  
**[5:33:08]** so we can just leave the grid and be  
**[5:33:11]** left with the label component when we  
**[5:33:13]** remove this let's go all the way to the  
**[5:33:14]** top and let's actually remove the image  
**[5:33:17]** upload component so it was right here go  
**[5:33:19]** ahead and remove it we don't need it  
**[5:33:21]** here instead of label we are going to  
**[5:33:23]** Target name and we're going to change  
**[5:33:26]** the label to name and right here I'm  
**[5:33:29]** going to change this text to category  
**[5:33:32]** name like this there we go this looks  
**[5:33:35]** much much better what we have to do now  
**[5:33:38]** is we have to add a new field here which  
**[5:33:41]** is going to be a select field which is  
**[5:33:44]** going to well uh provide us uh with the  
**[5:33:47]** options of existing Billboards that we  
**[5:33:50]** can attach to the category so for that  
**[5:33:53]** uh let's go ahead in our shaen  
**[5:33:57]** UI I'm going to zoom out just a little  
**[5:34:00]** bit and go ahead and find the select  
**[5:34:04]** component go ahead and install it using  
**[5:34:08]** npx uh shet cn- at latest at select so  
**[5:34:11]** I'm going to copy that from npm I'm  
**[5:34:13]** going to go into my terminal right here  
**[5:34:16]** whoops I pressed on something wrong so  
**[5:34:20]** terminal I will shut down the app and  
**[5:34:22]** I'm going to add the select component  
**[5:34:24]** and I'm going to confirm that after it's  
**[5:34:27]** been installed I am going to run my  
**[5:34:29]** project and refresh my page so let's  
**[5:34:33]** just wait a second for this to install  
**[5:34:35]** and mpm run Dev there we go and now I  
**[5:34:39]** can refresh this page and let me just  
**[5:34:42]** find a way to close the model there we  
**[5:34:45]** go okay and now what I am going to do  
**[5:34:49]** I'm going to copy this form field right  
**[5:34:51]** here and paste it just below uh just  
**[5:34:56]** below the name like that and I'm going  
**[5:34:58]** to change this to billboard ID like that  
**[5:35:01]** I'm going to change this to be billboard  
**[5:35:05]** so now I have the billboard label here  
**[5:35:07]** and this form field will control the  
**[5:35:10]** billboard ID value in my form values so  
**[5:35:15]** what I have to do is I have to use the  
**[5:35:17]** select component instead of the input  
**[5:35:20]** component right here so what I'm going  
**[5:35:22]** to do now is I'm actually going to  
**[5:35:23]** remove everything inside here and I'm  
**[5:35:26]** going to  
**[5:35:27]** write uh select from s/ components UI  
**[5:35:33]** select so make sure you imported that  
**[5:35:35]** right here  
**[5:35:39]** all right uh and inside let's give it a  
**[5:35:42]** disabled prop of loading let's give it  
**[5:35:44]** an on value change to be field.on change  
**[5:35:50]** let's give it a value of field.  
**[5:35:53]** value and let's give it a default value  
**[5:35:57]** of field. value as well so I'm going to  
**[5:36:00]** collapse all of this so you can see it  
**[5:36:03]** uh without me needing to expand my  
**[5:36:05]** screen so no information gets lost for  
**[5:36:07]** you  
**[5:36:08]** great now that I have that what I want  
**[5:36:12]** to do is I want to open uh I want to  
**[5:36:16]** open form control  
**[5:36:18]** inside we already have that imported and  
**[5:36:22]** inside of that I'm going to add the  
**[5:36:24]** select trigger from add/ components UI  
**[5:36:28]** select so make sure you've added that  
**[5:36:31]** right here and in here I'm going to give  
**[5:36:34]** it a default value again of fill  
**[5:36:38]** value I'm going to give it a  
**[5:36:40]** placeholder of select a  
**[5:36:44]** billboard and that is going to be uh  
**[5:36:48]** it oh my apologies no I made a mistake  
**[5:36:53]** so you can just go ahead and remove this  
**[5:36:55]** so these are not the props for the  
**[5:36:57]** select trigger instead these are the  
**[5:36:59]** props for select value so add a new  
**[5:37:02]** select value option here from add/  
**[5:37:05]** components UI select and this is is  
**[5:37:07]** where we're going to add those fields so  
**[5:37:09]** default value is going to be field.  
**[5:37:12]** Value Place holder is going to be select  
**[5:37:17]** a billboard like  
**[5:37:20]** this and that's it for our select value  
**[5:37:24]** uh and then just uh below this form  
**[5:37:28]** control but still inside of the select  
**[5:37:31]** form I'm going to add the select  
**[5:37:35]** content which you can also import add/  
**[5:37:38]** components uh UI select like this so  
**[5:37:41]** make sure you have the select the select  
**[5:37:43]** content select trigger and select value  
**[5:37:45]** and just confirm there should not be any  
**[5:37:48]** radics in your project great so now that  
**[5:37:51]** we have select content let's go back  
**[5:37:53]** here and in here we have to iterate over  
**[5:37:57]** our Billboards but that's not something  
**[5:37:59]** we have right now so let's go ahead and  
**[5:38:02]** add that let's go back in our page. TSX  
**[5:38:06]** uh right here and and let's fetch our  
**[5:38:08]** Billboards so const Billboards await  
**[5:38:12]** Prisma db.  
**[5:38:14]** billboard. find  
**[5:38:16]** many where ID sorry store ID is equal to  
**[5:38:21]** parents. store ID for that we also have  
**[5:38:24]** to add it here store ID string like that  
**[5:38:27]** so we are going to load all the  
**[5:38:29]** Billboards created in this store and  
**[5:38:31]** we're going to pass it right here so  
**[5:38:34]** Billboards Billboards like that  
**[5:38:36]** alongside my initial data and obviously  
**[5:38:39]** we also have to change the props in the  
**[5:38:41]** category form so let's go back in  
**[5:38:43]** category form before we iterate here and  
**[5:38:46]** let's find my props so here Billboards  
**[5:38:49]** are going to be a type of billboard from  
**[5:38:52]** Prisma client and make sure you put an  
**[5:38:54]** array at the end so import it from  
**[5:38:57]** Prisma CLI same place from category and  
**[5:38:59]** just add it to the category form props  
**[5:39:02]** great and now let's go back inside of  
**[5:39:04]** this select content right here and what  
**[5:39:07]** I'm going to do inside is I'm going to  
**[5:39:10]** run  
**[5:39:13]** Billboards of course I did not actually  
**[5:39:15]** extract the prop I only added a type to  
**[5:39:18]** the category form props but alongside  
**[5:39:21]** initial data I also have to add that  
**[5:39:23]** prop my apologies and now let's go back  
**[5:39:26]** here and let's run Billboards do map  
**[5:39:30]** individual billboard like that and let's  
**[5:39:33]** immediately return a select item from  
**[5:39:36]** add/ components UI select which is a  
**[5:39:38]** self closing uh sorry it's not a  
**[5:39:41]** self-closing  
**[5:39:42]** tag like  
**[5:39:44]** this inside we're going to render  
**[5:39:47]** billboard. label like that and in here  
**[5:39:51]** let's go ahead and give it a key of  
**[5:39:54]** billboard. let's give it a value of  
**[5:39:57]** billboard. ID as well there we go so now  
**[5:40:01]** you can see how I can select one of my  
**[5:40:04]** created Billboards so just for test I'm  
**[5:40:06]** going to create another one and I'm  
**[5:40:07]** going to call this well another one like  
**[5:40:10]** this and let me just upload a quick  
**[5:40:12]** image here so I'm going to try and  
**[5:40:14]** upload this for  
**[5:40:15]** example let's let's just wait a second  
**[5:40:18]** for this to  
**[5:40:19]** upload uh okay it's processing there we  
**[5:40:22]** go and create like that and that is  
**[5:40:25]** going to create another billboard so if  
**[5:40:27]** I go to categories and I click on add  
**[5:40:30]** new right here you can see I have either  
**[5:40:33]** another one or test perfect this is  
**[5:40:36]** exactly what I wanted uh and that is  
**[5:40:40]** pretty much it for our category form  
**[5:40:44]** what we have to do now is we have to  
**[5:40:46]** modify all of this uh API calls to match  
**[5:40:51]** uh the  
**[5:40:52]** actual API which we are going to create  
**[5:40:55]** as well so let's resolve the  
**[5:40:58]** onsubmit uh the edit is going to be to  
**[5:41:01]** patch SL API slpm store ID but instead  
**[5:41:04]** of categories it's going to be sorry  
**[5:41:06]** instead of buildo is going to be  
**[5:41:08]** categories and the same is true for post  
**[5:41:11]** and for the router push and for the  
**[5:41:14]** delete so what we can do is match this  
**[5:41:18]** this this and this and rename all of  
**[5:41:20]** those two categories like this there we  
**[5:41:24]** go and now instead of having toast  
**[5:41:27]** success so yeah our onsubmit is now  
**[5:41:30]** finished so what we Chang was this  
**[5:41:32]** categories this categories and this  
**[5:41:34]** categories but no we're not done yet we  
**[5:41:37]** can because we have to change the params  
**[5:41:38]** to category ID as well my  
**[5:41:41]** apologies once that is finished uh in  
**[5:41:44]** one delete let's go ahead uh and change  
**[5:41:47]** that here as well so category ID  
**[5:41:51]** here and instead of build word deleted  
**[5:41:53]** it's going to be category deleted and  
**[5:41:56]** after this what we're going to say here  
**[5:41:59]** is make sure you removed all products  
**[5:42:02]** using this category first so I just want  
**[5:42:05]** to give a bit more informative message  
**[5:42:08]** here and what we can do now is search  
**[5:42:13]** billboard just to see how many times we  
**[5:42:16]** mention Billboards to ensure that none  
**[5:42:19]** of the routes accidentally Still Point  
**[5:42:21]** to billboard so yes billboard ID is fine  
**[5:42:24]** billboard billboard this is all fine  
**[5:42:26]** great what I wanted to ensure that  
**[5:42:29]** accidentally no route was left behind  
**[5:42:33]** perfect and what we are going to do now  
**[5:42:35]** is I'm going to close everything  
**[5:42:37]** everything and we are actually going to  
**[5:42:39]** go ahead and we're going to do the very  
**[5:42:41]** same thing we just did with the client  
**[5:42:43]** we're going to do that with the API so  
**[5:42:46]** let's go into store ID and copy the  
**[5:42:48]** Billboards and paste it and rename it to  
**[5:42:51]** categories like this and first let's  
**[5:42:54]** resolve the categories route. TS right  
**[5:42:59]** here so let's change what's needed in  
**[5:43:02]** the body instead of label and image URL  
**[5:43:04]** we're going to use name and billboard ID  
**[5:43:07]** and no this is not a mistake remember we  
**[5:43:09]** are sending a billboard ID using this  
**[5:43:12]** form right here so if we select test now  
**[5:43:15]** our form will submit test billboard ID  
**[5:43:17]** if I select another one we're going to  
**[5:43:19]** choose the another one ID great so if  
**[5:43:22]** there is no name in that we can just say  
**[5:43:25]** name is required if there is no  
**[5:43:28]** billboard ID in that case we can just  
**[5:43:30]** say that billboard ID is required like  
**[5:43:34]** that the uh store ID can stay the same  
**[5:43:37]** because we need the store ID we're going  
**[5:43:39]** to have this check this is completely  
**[5:43:41]** fine they can stay exactly as it is and  
**[5:43:44]** instead of creating a billboard we're  
**[5:43:45]** going to create a category and we're  
**[5:43:47]** going to use prismad db. category for  
**[5:43:50]** that we are not going to use label we're  
**[5:43:52]** going to use name and we're going to  
**[5:43:54]** pass in billboard  
**[5:43:57]** ID like this and we're going to send  
**[5:44:00]** back the billboard and I'm just going to  
**[5:44:02]** rename this sorry we're going to send  
**[5:44:03]** back the category and we're going to  
**[5:44:05]** rename these two categories  
**[5:44:08]** like this perfect and now let's do the  
**[5:44:11]** same thing with the get route right here  
**[5:44:14]** so uh this store ID can stay the same  
**[5:44:18]** Billboards are going to be renamed to  
**[5:44:21]** categories Prisma db.  
**[5:44:24]** category go ahead and just push the  
**[5:44:26]** categories through the Json and rename  
**[5:44:28]** these two  
**[5:44:30]** categories perfect now let's search  
**[5:44:33]** through billboard here again to see that  
**[5:44:36]** it only appears is where we want it so  
**[5:44:38]** we have the billboard at in the body the  
**[5:44:40]** billboard check yes this is good that's  
**[5:44:43]** exactly what we want perfect and now  
**[5:44:47]** let's go ahead and let's fix the uh  
**[5:44:50]** billboard ID here so first we have to  
**[5:44:51]** rename it to category  
**[5:44:54]** ID like that and then we can go inside  
**[5:44:57]** of this route right here so first we are  
**[5:45:00]** not going to use the params billboard ID  
**[5:45:02]** instead it's going to be category ID  
**[5:45:05]** like that so replace that here and  
**[5:45:07]** replace category ID is required we are  
**[5:45:09]** not going to find the billboard we are  
**[5:45:11]** going to find the category so Prisma be.  
**[5:45:14]** category here as well and perm. category  
**[5:45:17]** ID and return the category and just  
**[5:45:19]** change this to category unorg as well  
**[5:45:23]** perfect so we just fixed our get route  
**[5:45:25]** now let's go ahead and resolve our patch  
**[5:45:27]** route so yes we still have the store ID  
**[5:45:29]** but we no longer have uh billboard ID  
**[5:45:32]** instead it's category ID now let's fix  
**[5:45:35]** this error right here bill ID and  
**[5:45:38]** category ID is  
**[5:45:41]** required this is a patch route meaning  
**[5:45:44]** that this is how we update our category  
**[5:45:46]** our patch route does not accept label  
**[5:45:49]** and image URL that's for billboard in  
**[5:45:52]** our case we need name and billboard ID  
**[5:45:55]** so let's change this to name and write  
**[5:45:59]** name is required and billboard ID and  
**[5:46:02]** just write billboard ID is required  
**[5:46:07]** this authorization step can can stay the  
**[5:46:09]** same and instead of creating a billboard  
**[5:46:11]** sorry instead of updating the billboard  
**[5:46:13]** we're going to update the category so  
**[5:46:14]** pris db. category and instead of ID  
**[5:46:18]** params billboard ID it's going to be  
**[5:46:19]** category ID data is going to be name and  
**[5:46:23]** the other option is going to be  
**[5:46:25]** billboard ID and send back the billboard  
**[5:46:28]** and change this to  
**[5:46:33]** category like that great and all that's  
**[5:46:36]** left is to fix the delete route right  
**[5:46:39]** here and that won't be too hard so uh  
**[5:46:43]** let me just find it there we go we have  
**[5:46:45]** to change this to category ID  
**[5:46:47]** again we have to change this to category  
**[5:46:50]** ID rename this to  
**[5:46:52]** category like that this authorization  
**[5:46:56]** step can stay the same instead of  
**[5:46:58]** billboard deleting it's going to be  
**[5:46:59]** category  
**[5:47:00]** deleting so prismad db. category and  
**[5:47:04]** par. category ID like that and just  
**[5:47:07]** return the category and change this to  
**[5:47:11]** category like that perfect now let's go  
**[5:47:14]** and search billboard through this just  
**[5:47:17]** to see that billboard only appears where  
**[5:47:20]** we want it to appear and it's not  
**[5:47:22]** accidentally left somewhere else perfect  
**[5:47:25]** now that we have that let's go ahead and  
**[5:47:29]** let's try and create our category so I'm  
**[5:47:32]** going to go here I'm going to refresh  
**[5:47:34]** this I'm going to name this category  
**[5:47:36]** test category and I'm going to choose  
**[5:47:38]** the I don't know whatever billboard I  
**[5:47:40]** want and I will immediately open my  
**[5:47:42]** network tab just because I want to be  
**[5:47:44]** aware of what's going on I'm going to  
**[5:47:46]** click create let's see if something will  
**[5:47:49]** go wrong or will it work looks like it  
**[5:47:52]** works exactly as it should I have the  
**[5:47:54]** store ID I have the billboard ID I have  
**[5:47:56]** the name and I got redirected to my  
**[5:47:59]** categories page and you can see that my  
**[5:48:00]** category is right here perfect and let's  
**[5:48:04]** go ahead and test this route right here  
**[5:48:06]** so I'm going to go here and  
**[5:48:08]** paste and there we go I see the test  
**[5:48:11]** category so my API routes are working  
**[5:48:14]** and what is not working right now is  
**[5:48:17]** this functions right here so copy ID is  
**[5:48:19]** probably working yeah that is exactly  
**[5:48:21]** the same but the Le and update need to  
**[5:48:24]** be modified so let's go ahead and modify  
**[5:48:26]** that I'm going to go in my components  
**[5:48:28]** I'm going to go sorry I'm going to go  
**[5:48:29]** into app folder into dashboard into  
**[5:48:32]** routes categories components and let's  
**[5:48:35]** go inside C action right here rename the  
**[5:48:38]** billboard column to category column like  
**[5:48:42]** this let's change this to category ID  
**[5:48:45]** copied to clipboard let's change this to  
**[5:48:49]** categories like  
**[5:48:50]** that category deleted and make sure you  
**[5:48:54]** removed all products using this category  
**[5:48:59]** first like that and instead of  
**[5:49:02]** redirecting the edit to Billboards it's  
**[5:49:05]** going to be categories so let's just  
**[5:49:07]** search Billboards again and there we go  
**[5:49:10]** no instances of billboards here so let's  
**[5:49:12]** see if that is truly it I'm going to go  
**[5:49:15]** ahead and try and update  
**[5:49:18]** this okay there we go we're here test  
**[5:49:21]** category I'm going to change this to  
**[5:49:23]** test Category 2 and select test for the  
**[5:49:25]** billboard and save my  
**[5:49:27]** changes there we go the billboard is now  
**[5:49:29]** test and the name is test Category 2  
**[5:49:32]** let's check and try the create another  
**[5:49:34]** one this is going to be search  
**[5:49:38]** I'm going to choose another one and  
**[5:49:39]** click  
**[5:49:40]** create and let's try and search search  
**[5:49:43]** is working test is working let's going  
**[5:49:46]** to try and delete from  
**[5:49:50]** here looks like it's working and let's  
**[5:49:53]** try and delete uh from the  
**[5:49:57]** form there we go looks like that is  
**[5:50:00]** working as well and before we move on  
**[5:50:03]** make sure you have at least one category  
**[5:50:04]** so I'm going to add shoes for example  
**[5:50:07]** and I'm just going to add a random  
**[5:50:08]** billboard so we can safely continue to  
**[5:50:10]** the next route great great job we're  
**[5:50:14]** going to continue and now we're going to  
**[5:50:16]** add the entity for our colors so let's  
**[5:50:20]** go ahead U sorry not colors sizes so  
**[5:50:23]** that's what we're going to do first I  
**[5:50:24]** mean it doesn't really matter but that's  
**[5:50:26]** the order I want to go in so let's go in  
**[5:50:28]** our Prima uh Prisma schema. Prisma right  
**[5:50:31]** here and let's create a model for size  
**[5:50:34]** so model size is going to have an ID  
**[5:50:37]** which is a string it's a type of ID and  
**[5:50:41]** the default value is uu ID like that  
**[5:50:45]** it's going to have a store ID which is a  
**[5:50:47]** string and it's going to have a relation  
**[5:50:49]** to the store the same way we did for  
**[5:50:52]** Billboards and categories so relation is  
**[5:50:54]** going to be store to size like that with  
**[5:50:57]** fields which hold the field sorry which  
**[5:51:00]** hold the store ID and references which  
**[5:51:03]** hold the ID so nothing you have not seen  
**[5:51:06]** before let's go ahead and resolve this  
**[5:51:08]** error by going back to the store and  
**[5:51:11]** adding  
**[5:51:12]** stores store array and  
**[5:51:16]** relation store to size like that and  
**[5:51:20]** let's just see uh what went wrong so yes  
**[5:51:23]** I accidentally wrote stores stores  
**[5:51:25]** that's not what I meant I meant to write  
**[5:51:27]** sizes and size and we have stored the  
**[5:51:32]** size like that and now let's go back to  
**[5:51:35]** our size down here and the error is gone  
**[5:51:38]** we do have a warning but we know how to  
**[5:51:40]** resolve that let's give this a name of  
**[5:51:43]** string and a value of string as well  
**[5:51:47]** products U my pardon we are going to add  
**[5:51:50]** products but later when we actually  
**[5:51:52]** create the product model so for now  
**[5:51:54]** we're not going to do that last it's  
**[5:51:56]** going to have created ad which is a date  
**[5:51:58]** time default is going to be now like  
**[5:52:02]** that and updated at is going to be at  
**[5:52:05]** update sorry it's going to be uh date  
**[5:52:08]** time at updated at like that and let's  
**[5:52:11]** add the  
**[5:52:13]** index store ID like that great and now  
**[5:52:17]** you already know uh what we have to do  
**[5:52:20]** so let's go ahead let's shut down the  
**[5:52:22]** application and run npx Prisma generate  
**[5:52:25]** like that and now let's go ahead and  
**[5:52:28]** let's run npx Prisma DB Bush and press  
**[5:52:32]** enter and that is going to push  
**[5:52:34]** everything to Planet scale let's just  
**[5:52:36]** wait a couple of seconds and there we go  
**[5:52:38]** we can run the app again perfect so just  
**[5:52:42]** refresh your application so that  
**[5:52:43]** everything is working fine and let's go  
**[5:52:46]** ahead and we're going to do the same  
**[5:52:48]** thing uh we did uh with the Billboards  
**[5:52:52]** and categories so let's go  
**[5:52:54]** ahead inside our app folder dashboard  
**[5:52:58]** store ID routes copy the Billboards and  
**[5:53:01]** paste them inside the routes so now you  
**[5:53:03]** have Billboards Billboards copy  
**[5:53:04]** categories and settings and and rename  
**[5:53:07]** this to sizes like that let's go inside  
**[5:53:11]** the page DSX right here and well before  
**[5:53:15]** we do anything here what I want to do is  
**[5:53:17]** I want to go inside my main navigation  
**[5:53:20]** and I just want to copy uh these  
**[5:53:23]** categories uh rematch this to sizes like  
**[5:53:27]** this and add a label sizes like that so  
**[5:53:30]** after categories we're going to have  
**[5:53:32]** sizes which for now is loading the  
**[5:53:34]** Billboards so let's go ahead and resolve  
**[5:53:36]** that  
**[5:53:36]** so right here I'm in my routes sizes  
**[5:53:40]** folder in this which is practically this  
**[5:53:42]** Billboards folder that I just copied so  
**[5:53:45]** we're going to go ahead and resolve that  
**[5:53:46]** so first let we name it to sizes page  
**[5:53:49]** next we're not going to load Billboards  
**[5:53:51]** we are going to load sizes so we're  
**[5:53:53]** going to use Prisma DB do sizes sorry do  
**[5:53:57]** size like that and this can stay the  
**[5:54:00]** same instead of formatted Billboards  
**[5:54:02]** it's going to be formatted sizes so  
**[5:54:06]** let's go ahead and pass that here and  
**[5:54:08]** instead of using Billboards we're going  
**[5:54:09]** to use sizes like that instead of having  
**[5:54:13]** uh ID Item ID and label we're not going  
**[5:54:16]** to have label we're going to have name  
**[5:54:17]** which is item. name and we're also going  
**[5:54:20]** to have value which is item. value like  
**[5:54:24]** this so now what we have to resolve is  
**[5:54:26]** the column so let's go inside of my  
**[5:54:29]** components columns right here and rename  
**[5:54:32]** the billboard column to size column like  
**[5:54:35]** that and this size column uh is going to  
**[5:54:38]** have an ID it's going to have a name and  
**[5:54:41]** it's going to have a value like this so  
**[5:54:44]** we can change this accessory key to name  
**[5:54:48]** header to name and we can just copy this  
**[5:54:51]** and rame this to value and value right  
**[5:54:56]** here great now that we resolved that we  
**[5:55:01]** can go back into our page right here and  
**[5:55:04]** let's fix this import to be size column  
**[5:55:08]** right here perfect and now let's go  
**[5:55:11]** ahead and rename this billboard client  
**[5:55:13]** to our actual size client so first let's  
**[5:55:17]** fix this broken import to be size column  
**[5:55:21]** and now let's find all instances of  
**[5:55:23]** billboard client so I have three of them  
**[5:55:25]** and call it sizes client like  
**[5:55:30]** this uh great and now we can go back  
**[5:55:33]** into page. DSX and my apology let's not  
**[5:55:37]** call it  
**[5:55:38]** um Yes actually everything is okay all  
**[5:55:41]** right uh and let's just fix this so  
**[5:55:44]** sizes client like that and just paste it  
**[5:55:47]** right here there we go now let's go back  
**[5:55:52]** uh inside of this client right here so  
**[5:55:55]** we already fixed this to be size column  
**[5:55:57]** that is great and let's just rename this  
**[5:55:59]** to sizes right here uh inside and once  
**[5:56:04]** that is done let's change this to man  
**[5:56:06]** sizes for your  
**[5:56:08]** store and let's change this to go to  
**[5:56:11]** slash sizes instead of uh SL  
**[5:56:15]** Billboards API calls for sizes entity  
**[5:56:19]** name is sizes and entity ID is size ID  
**[5:56:23]** like this there we go great so now that  
**[5:56:26]** we have that uh what we can go ahead is  
**[5:56:30]** well let's change the search key to be  
**[5:56:32]** name if you want to you can also make it  
**[5:56:35]** value it's going to depend depend on uh  
**[5:56:37]** well it's your it's your personal  
**[5:56:38]** opinion of course now let's go ahead and  
**[5:56:41]** let's go and modify this billboard ID to  
**[5:56:44]** be size ID so inside choose size ID like  
**[5:56:48]** this and go inside page. TSX of that  
**[5:56:52]** file so we're going to rename this  
**[5:56:54]** billboard page to size page like this  
**[5:56:57]** and instead of having a billboard ID  
**[5:56:58]** we're going to have the size ID instead  
**[5:57:01]** of calling the constant billboard it's  
**[5:57:02]** going to be size and we're going to use  
**[5:57:04]** prism db. size like that and we're going  
**[5:57:07]** to pass in this size right here great so  
**[5:57:11]** let's go ahead in the components and  
**[5:57:13]** rename the billboard form to size form  
**[5:57:16]** so we can go back into page and just  
**[5:57:18]** save the file like this and now let's go  
**[5:57:21]** back in the size form and let's uh  
**[5:57:24]** rename all the instances of billboard  
**[5:57:27]** form like this the same thing we already  
**[5:57:30]** did to uh size form like this and you  
**[5:57:34]** can just save the file and then you can  
**[5:57:35]** go back to page TSX and rename this to  
**[5:57:38]** size form as well there we go and of  
**[5:57:42]** course the initial data is now uh not uh  
**[5:57:46]** compatible so let's go back inside size  
**[5:57:48]** form and change the initial data from  
**[5:57:49]** billboard to size which can import from  
**[5:57:53]** Prisma client and remove the billboard  
**[5:57:55]** from it there we go  
**[5:57:57]** nice what we have to do now is change  
**[5:58:00]** the form schema so instead of having a  
**[5:58:03]** label and image it's going to have a  
**[5:58:05]** name and is going to have a value like  
**[5:58:09]** this meaning that we also have to modify  
**[5:58:12]** that inside of here so name and value  
**[5:58:15]** like that perfect so now let's click add  
**[5:58:18]** new in this sizes so we can see that we  
**[5:58:20]** redirected correctly there we go sizes  
**[5:58:23]** Slash new great and now let's change the  
**[5:58:25]** dynamic messages here so Billboards are  
**[5:58:28]** going to be  
**[5:58:30]** sizes so size singular and this is going  
**[5:58:33]** to be size and all of that looks good  
**[5:58:37]** great now let's edit the forms before we  
**[5:58:40]** go to the functions so instead of uh  
**[5:58:43]** we're not going to have this image  
**[5:58:45]** upload so you can remove this entire  
**[5:58:46]** field and just leave the grid the first  
**[5:58:49]** one is going to be name and it's going  
**[5:58:51]** to be name like that uh and let's see  
**[5:58:55]** what  
**[5:58:56]** else uh we're going to call this size  
**[5:59:00]** name like this and then you can just go  
**[5:59:03]** ahead and copy this entire warm field  
**[5:59:06]** and rename this value and rename this  
**[5:59:09]** value as well and this is going to be  
**[5:59:12]** size value like that uh perfect so  
**[5:59:16]** that's exactly what we need for this now  
**[5:59:19]** let's go ahead and let's resolve our  
**[5:59:21]** onsubmit so instead of billboards it's  
**[5:59:24]** going to go sizes instead of using  
**[5:59:26]** parents. billboard ID it's going to use  
**[5:59:29]** size ID because that's what we named our  
**[5:59:32]** folder all right this looks fine let's  
**[5:59:35]** not now resolve on theit so again  
**[5:59:37]** instead of billboard it's going to be  
**[5:59:39]** sizes and instead of par. billboard ID  
**[5:59:42]** it's going to be size ID like this  
**[5:59:45]** instead of billboard deleted it's going  
**[5:59:46]** to be size deleted and we're going to  
**[5:59:49]** write make sure you removed all products  
**[5:59:52]** using this size first so that's going to  
**[5:59:55]** be a more informative message and let's  
**[5:59:57]** search through our code for billboard so  
**[6:00:00]** no instances this looks good uh great  
**[6:00:05]** and now let's go ahead and create our  
**[6:00:07]** API routes so I'm going to collapse  
**[6:00:09]** everything right here I'm going to go  
**[6:00:11]** into app folder API uh in store ID and  
**[6:00:16]** I'm going to copy the Billboards and  
**[6:00:18]** paste it right here and rename it to  
**[6:00:20]** sizes like that so let's go and fix the  
**[6:00:23]** first route inside of here so instead of  
**[6:00:27]** label and image URL we're going to have  
**[6:00:28]** name and value if we don't have name in  
**[6:00:31]** that case let's say that name is  
**[6:00:33]** required if we don't have value in that  
**[6:00:36]** case of course value is  
**[6:00:40]** required we can leave the uh  
**[6:00:42]** authorization part to stay the same but  
**[6:00:45]** instead of using billboard we're going  
**[6:00:47]** to use size instead of the constant  
**[6:00:49]** being named billboard it's going to be  
**[6:00:51]** size again and name is going to be  
**[6:00:54]** instead of label and value is going to  
**[6:00:56]** be instead of image URL and make sure  
**[6:00:58]** you uh return the size and instead of  
**[6:01:01]** billboards it's going to be  
**[6:01:03]** sizes host like this  
**[6:01:06]** uh great now let's also resolve the get  
**[6:01:09]** so this is fine but instead of  
**[6:01:11]** billboards it's going to be sizes  
**[6:01:13]** instead of Prisma theb that billboard is  
**[6:01:14]** going to be size and you can just paste  
**[6:01:17]** that and rename this to sizes as well  
**[6:01:21]** great and instead of this folder being  
**[6:01:23]** billboard ID it's going to be size ID  
**[6:01:26]** inside so let's go inside let's resolve  
**[6:01:29]** our get functions instead of size ID  
**[6:01:32]** it's going to have sorry instead of  
**[6:01:34]** billboard ID it's going to have size  
**[6:01:35]** size ID so let's go ahead and fix that  
**[6:01:38]** here and write size ID is required  
**[6:01:40]** instead of billboard it's going to be  
**[6:01:42]** size so meaning Prisma db. size and same  
**[6:01:46]** thing for the params here and return the  
**[6:01:49]** size and here we're going to write size  
**[6:01:52]** get perfect now let's go ahead and let's  
**[6:01:55]** resolve our patch function here so again  
**[6:01:58]** instead of billboard ID is going to be  
**[6:02:00]** size ID like that instead of the body  
**[6:02:03]** being a label an image URL it's going to  
**[6:02:04]** be name and value so we can check if we  
**[6:02:07]** don't have name in that case name is  
**[6:02:10]** required same thing for Value like this  
**[6:02:13]** so value is required and params do size  
**[6:02:17]** ID meaning size ID is required this can  
**[6:02:21]** stay the same instead of creating a  
**[6:02:24]** billboard we're creating a size sorry  
**[6:02:26]** updating a size meaning size update many  
**[6:02:30]** size ID and we're passing the name and  
**[6:02:34]** value like this and just just return the  
**[6:02:37]** size and change this to size patch and  
**[6:02:41]** last part is the delete so same thing  
**[6:02:43]** it's going to have size ID meaning we  
**[6:02:46]** check for params size ID size ID is  
**[6:02:49]** required authorization can stay the same  
**[6:02:52]** instead of deleting a billboard we are  
**[6:02:53]** deleting a size so size. delete money  
**[6:02:56]** and size ID and just paste in the size  
**[6:03:01]** and you can just rename this to size as  
**[6:03:05]** well  
**[6:03:06]** perfect now let's go ahead and run  
**[6:03:09]** billboard through here to ensure nothing  
**[6:03:11]** has left and through this one as well  
**[6:03:13]** billboard all right so this looks like  
**[6:03:16]** it could work let's go ahead I'm going  
**[6:03:18]** to prepare my network tab right here I'm  
**[6:03:21]** going to create a size called small with  
**[6:03:24]** value of s and click create and there we  
**[6:03:27]** go looks like everything is working fine  
**[6:03:31]** so now let's go and fix our cell actions  
**[6:03:34]** so I'm going to close everything  
**[6:03:35]** everything going to app dashboard routes  
**[6:03:38]** sizes components cell action right here  
**[6:03:41]** instead of using the billboard column  
**[6:03:43]** I'll be using the size  
**[6:03:45]** column like that instead of billboard ID  
**[6:03:49]** is going to be size ID for the on delete  
**[6:03:52]** instead of billboards it's going to be  
**[6:03:54]** sizes and it's going to says size  
**[6:03:56]** deleted and make sure you removed all  
**[6:03:59]** products using this size first like this  
**[6:04:04]** uh and for the update we're not going to  
**[6:04:05]** redirect to/ billboard b/ sizes like  
**[6:04:09]** that and I think that should be it so  
**[6:04:12]** let's go ahead and try and update this  
**[6:04:14]** now so we just notice that the ID is  
**[6:04:17]** working I'm going to update the size to  
**[6:04:19]** M for example and update this to medium  
**[6:04:22]** and click save changes and let's see if  
**[6:04:24]** that's going to work so it says size  
**[6:04:26]** updated great let's add another one so  
**[6:04:29]** this is going to be large value of L and  
**[6:04:32]** click  
**[6:04:33]** create we have two of them let's see if  
**[6:04:36]** we can search medium like that large  
**[6:04:39]** great perfect now let's just check the  
**[6:04:42]** API routes in a browser right here so  
**[6:04:45]** I'm going to paste this and there we go  
**[6:04:46]** looks like it's working let's test the  
**[6:04:48]** individual  
**[6:04:51]** size uh let's see oh we're having some  
**[6:04:55]** errors let's see what that is about okay  
**[6:04:58]** so the error was I copied an invalid ID  
**[6:05:01]** it seems oh yeah I missed a zero so let  
**[6:05:03]** me just copy this again yes it's working  
**[6:05:06]** fine yeah there we go my apologies  
**[6:05:08]** everything is fine uh great and that's  
**[6:05:12]** it so our sizes is now complete and we  
**[6:05:15]** can go on and create uh the colors so  
**[6:05:19]** let's continue and let's create our  
**[6:05:21]** colors now so this is going to be very  
**[6:05:23]** simple because it's exactly the same as  
**[6:05:26]** sizes except it's going to be well  
**[6:05:29]** obviously named colors and it's going to  
**[6:05:31]** have some different uh category uh  
**[6:05:34]** different IDs tou color ID instead of  
**[6:05:36]** size ID so let's go into Prisma schema.  
**[6:05:39]** Prisma right here and we can actually  
**[6:05:41]** copy uh the model size and paste it and  
**[6:05:45]** we're just going to rename that to model  
**[6:05:49]** color like this and instead of store to  
**[6:05:52]** size it's going to be stored to color  
**[6:05:54]** like that uh like this and let's go back  
**[6:05:58]** into our store at the top you can copy  
**[6:06:01]** this line and just name it colors and  
**[6:06:04]** use the color model and use store to  
**[6:06:09]** color like this and there we go the  
**[6:06:12]** error is gone and this is our new model  
**[6:06:15]** for color so it's exactly the same as  
**[6:06:17]** size it's going to have a name and a  
**[6:06:19]** value great so now what I want to do is  
**[6:06:23]** uh obviously we have to go to terminal  
**[6:06:25]** and we have to run npx Prisma  
**[6:06:29]** generate like this so go ahead and write  
**[6:06:31]** this and press enter and now go ahead  
**[6:06:34]** and run npx DB push and press enter  
**[6:06:39]** again and let's see if everything is  
**[6:06:41]** working there we go and now you can run  
**[6:06:44]** your project again and just refresh the  
**[6:06:48]** page like this great now let's go into  
**[6:06:51]** our main nav in components and after  
**[6:06:55]** sizes go ahead and create the colors so  
**[6:06:59]** I'm going to replace these two routes  
**[6:07:00]** with colors and the label is going to be  
**[6:07:03]** colors like this and if we click click  
**[6:07:06]** we have a 404 here great so let's go  
**[6:07:09]** into the app folder dashboard  
**[6:07:12]** routes and I'm going to copy the sizes  
**[6:07:15]** this time because it's the most similar  
**[6:07:17]** to Colors so just rename this to colors  
**[6:07:20]** like  
**[6:07:21]** that uh refresh again and there we go  
**[6:07:23]** now colors load exactly the same what  
**[6:07:25]** sizes does so let's go ahead and resolve  
**[6:07:28]** that so we can rename the sizes page to  
**[6:07:30]** Colors page like this instead of  
**[6:07:33]** searching for sizes we're going search  
**[6:07:35]** for colors and use Prisma Tob do color  
**[6:07:38]** like that instead of having formatted  
**[6:07:40]** size it is going to be formatted colors  
**[6:07:44]** and instead of sizes it's going to be  
**[6:07:45]** colors that map like that and you can  
**[6:07:49]** see that this is pretty much the same  
**[6:07:52]** we're just going to pass in the  
**[6:07:53]** formatted colors like that and now let's  
**[6:07:55]** just rename the column here so go into  
**[6:07:58]** components uh columns. DS and rename the  
**[6:08:02]** size column to color column  
**[6:08:06]** uh like this so one difference that  
**[6:08:09]** color is going to have that Size Doesn't  
**[6:08:11]** is going to have a special cell here so  
**[6:08:14]** go ahead and add cell go ahead and  
**[6:08:16]** extract the row and return uh this Arrow  
**[6:08:20]** function and open a div like this and  
**[6:08:23]** give it a class name of flex items D  
**[6:08:26]** Center and GAP dx-2 and what we're going  
**[6:08:29]** to do inside is we're going to render  
**[6:08:32]** uh the actual value and we're also going  
**[6:08:36]** to create a div uh which is going to  
**[6:08:39]** have uh which is going to display our  
**[6:08:41]** color because I think that's really cool  
**[6:08:43]** so it's going to be a self closing tag  
**[6:08:45]** give it the class name of h-6  
**[6:08:49]** w-6 rounded D full and Border like that  
**[6:08:54]** and also give it a style of background  
**[6:08:59]** color to be equal to row. original.  
**[6:09:03]** Value like this so if you're wondering  
**[6:09:05]** why am I not using Dynamic classes in  
**[6:09:08]** this one that is because Tailwind only  
**[6:09:11]** works uh with predefined fully written  
**[6:09:14]** classes so there is uh basically it uses  
**[6:09:17]** just in time compiler which means that  
**[6:09:19]** if you do Dynamic classes there is a  
**[6:09:21]** chance that Tailwind is not going to  
**[6:09:23]** compile that CSS and your styles are not  
**[6:09:26]** going to work so it's safer to use Style  
**[6:09:28]** with such Dynamic classes so otherwise  
**[6:09:31]** we're going to have to do something like  
**[6:09:32]** BG and then inside we'll pass in our d  
**[6:09:35]** class but if there's a chance that  
**[6:09:38]** doesn't work there are some problems  
**[6:09:39]** with tailwind and those kind of specific  
**[6:09:43]** styling great now that we have this uh  
**[6:09:46]** let's go ahead and let's go back inside  
**[6:09:48]** page. DSX and let's modify the size  
**[6:09:52]** column to color column like that so just  
**[6:09:56]** go ahead and paste this here perfect and  
**[6:09:58]** now we have to modify the sizes client  
**[6:10:02]** so let's go into this client right here  
**[6:10:05]** and let's modify this column to be color  
**[6:10:07]** column like that and rename the instance  
**[6:10:10]** of sizes client to color client and  
**[6:10:13]** let's actually make it colors client to  
**[6:10:16]** follow uh the  
**[6:10:18]** proper uh the proper naming let's go  
**[6:10:20]** back into page. DSX and let's import the  
**[6:10:24]** colors client like that and let's just  
**[6:10:28]** paste it here there we go and now let's  
**[6:10:31]** go back into this client right here  
**[6:10:35]** and first thing I want to modify the  
**[6:10:38]** title instead of sizes is going to say  
**[6:10:40]** colors and manage colors for your store  
**[6:10:44]** the add new is going to go to slash  
**[6:10:46]** colors SL new like that and the API is  
**[6:10:49]** going to AP calls for colors and entity  
**[6:10:53]** name is going to be colors entity ID  
**[6:10:55]** name is going to be color ID just like  
**[6:10:58]** that perfect uh and now what we have to  
**[6:11:01]** do is we actually have to create this  
**[6:11:03]** add new route so let's go Ahad head and  
**[6:11:05]** just rename this size ID to be color ID  
**[6:11:09]** like that let's go ahead and let's go  
**[6:11:11]** inside so size page is now going to be  
**[6:11:14]** color  
**[6:11:16]** page it's not going to have size ID it's  
**[6:11:19]** going to have color ID we're not going  
**[6:11:21]** to search for size we're going to search  
**[6:11:23]** for color using Prisma so Prisma docolor  
**[6:11:26]** and params docolor ID like that and  
**[6:11:29]** we're going to pass in the color like  
**[6:11:31]** that perfect so now let's go into  
**[6:11:33]** components and let's replace the size  
**[6:11:35]** form to be color form so we can go back  
**[6:11:38]** in page and just save this uh input  
**[6:11:41]** right here so make sure you reimport  
**[6:11:43]** this from Color dash form great now  
**[6:11:46]** inside let's go ahead and change all  
**[6:11:49]** instances of size  
**[6:11:51]** form uh into color form so color form  
**[6:11:55]** like this perfect and the initial data  
**[6:11:58]** here is not going to be size it's going  
**[6:12:00]** to be color from Prisma client so go  
**[6:12:03]** ahead and assign that right here here uh  
**[6:12:06]** great and now go back into page. CSX of  
**[6:12:09]** this individual color ID and change the  
**[6:12:12]** size form to color form like  
**[6:12:15]** that now let's go in our color form and  
**[6:12:18]** let's change the schema for the value  
**[6:12:21]** just a little bit so yes it's going to  
**[6:12:22]** be a string but it's going to have a  
**[6:12:25]** minimum of four characters and it's  
**[6:12:27]** going to follow the Rex uh for our  
**[6:12:31]** specific hex so we're going to add a  
**[6:12:34]** slash we're going to add a carrot a  
**[6:12:36]** hashtag and we're going to end the Slash  
**[6:12:39]** and I'm going to add a specific message  
**[6:12:41]** here to say a string must be a valid hex  
**[6:12:46]** code so we want to confirm that only hex  
**[6:12:49]** codes can be entered in our form so  
**[6:12:52]** let's actually click add new to see uh  
**[6:12:54]** what we are working with here perfect  
**[6:12:57]** and now we have all of this things for  
**[6:12:59]** the color but let's just uh rename uh  
**[6:13:03]** instances of text size to color so color  
**[6:13:06]** like that and color updated like this  
**[6:13:11]** perfect so we're going to resolve the  
**[6:13:12]** onsubmit and on delete later for now  
**[6:13:14]** let's go ahead and focus on our forms to  
**[6:13:17]** see uh what exactly we have to change  
**[6:13:20]** here great so it's not going to be size  
**[6:13:23]** name it's going to be color name here  
**[6:13:25]** and that is pretty much it and now this  
**[6:13:27]** is going to be a size value but uh along  
**[6:13:31]** this input we are also going to add a  
**[6:13:33]** little dot which is going to show the  
**[6:13:35]** current color so let's wrap this input  
**[6:13:37]** into a div right  
**[6:13:40]** here like that and let's give it a class  
**[6:13:43]** name of flex items D Center and GAP  
**[6:13:47]** dx-4 like that and Below I'm going to  
**[6:13:51]** add a div it's going to be actually a  
**[6:13:53]** self-closing  
**[6:13:56]** div let's give it a class name of border  
**[6:14:00]** p-4 and rounded Dash po so you can see  
**[6:14:04]** how now we have a little color right  
**[6:14:06]** here and a style is going to be  
**[6:14:09]** background color field. value like that  
**[6:14:14]** so now if I write a hex code for Black  
**[6:14:17]** you can see that it's going to become  
**[6:14:19]** black if I write a hex code for white it  
**[6:14:21]** becomes white that's exactly what we  
**[6:14:24]** want perfect and that's it for our form  
**[6:14:28]** now let's go in our onsubmit and let's  
**[6:14:30]** modify the instances of the text size  
**[6:14:33]** into colors so  
**[6:14:35]** colors right here and colors here  
**[6:14:38]** instead of param size ID it's going to  
**[6:14:41]** be color ID and that is it for the  
**[6:14:44]** onsubmit now let's go into the on Delite  
**[6:14:46]** same thing here so colors and par. color  
**[6:14:49]** ID and for the message uh of those  
**[6:14:53]** success just color deleted and here make  
**[6:14:55]** sure you removed all products using this  
**[6:14:57]** color first there we go let's search for  
**[6:15:01]** size uh okay this is a size of button  
**[6:15:04]** that is fine and nothing else perfect so  
**[6:15:09]** now let's go ahead uh and let's create  
**[6:15:11]** the API routes for this so the good  
**[6:15:14]** thing is that they are exactly the same  
**[6:15:17]** as sizes so we're just going to have to  
**[6:15:19]** rename them great so just go ahead and  
**[6:15:22]** copy these sizes right here and rename  
**[6:15:25]** them to colors like that perfect let's  
**[6:15:28]** go ahead and resolve the first one so  
**[6:15:30]** name and value stays exactly the same  
**[6:15:33]** everything stays exactly the same but  
**[6:15:35]** size it's not going to be size it's  
**[6:15:37]** going to be color and it's going to be  
**[6:15:38]** Prisma db. color. create and we're going  
**[6:15:41]** to send the color and the error message  
**[6:15:43]** is going to log colors post perfect now  
**[6:15:47]** let's resolve the get function so same  
**[6:15:49]** thing here we are not calling the sizes  
**[6:15:51]** we are calling the colors meaning prism  
**[6:15:53]** db. color and send the colors and just  
**[6:15:56]** fix the error message to colors that was  
**[6:15:59]** very fast great and now let's go ahead  
**[6:16:02]** and rename this size ID to color ID like  
**[6:16:05]** that and let's go inside this route  
**[6:16:08]** change this parameter to color ID like  
**[6:16:11]** that replace it right here and just  
**[6:16:14]** write color ID is required we are not  
**[6:16:17]** finding a size we are finding a color so  
**[6:16:20]** Prisma db. color and par. color ID and  
**[6:16:24]** of course uh replace size with the new  
**[6:16:27]** constant and replace this with coloror  
**[6:16:30]** get perfect now let's resolve the patch  
**[6:16:33]** so instead of size ID again it's color  
**[6:16:36]** ID meaning that we have to replace that  
**[6:16:38]** here as well color ID and color ID is  
**[6:16:42]** required the authorization stays the  
**[6:16:45]** same but we are not updating size we are  
**[6:16:48]** updating the color meaning Prisma doc  
**[6:16:50]** color. update many and par. color ID and  
**[6:16:54]** we send the color in the Json and let's  
**[6:16:57]** just rename this the color as well and  
**[6:17:00]** the delete is the very same thing in the  
**[6:17:03]** parameters it's color ID in instead of  
**[6:17:05]** the size ID so check that here as well  
**[6:17:08]** and color ID is required authorization  
**[6:17:12]** stays the same and we are not deleting  
**[6:17:14]** size we are deleting a color so Prisma  
**[6:17:16]** db. color. delete money and par. color  
**[6:17:20]** ID and of course the response is color  
**[6:17:24]** and lastly color delete now let's go  
**[6:17:27]** ahead and search for size here no  
**[6:17:29]** instances great no size here perfect  
**[6:17:33]** let's go ahead and see if this works so  
**[6:17:35]** I'm going to refresh here I'm going to  
**[6:17:37]** name my color black and I'm going to add  
**[6:17:39]** a hex value for the color black and  
**[6:17:42]** click create and let's see it says color  
**[6:17:45]** created let's see if I can search black  
**[6:17:48]** white result returns nothing perfect now  
**[6:17:51]** let's resolve all our cell actions so  
**[6:17:55]** close everything go into the app folder  
**[6:17:58]** into the dashboard routes colors  
**[6:18:01]** components and just select cell action  
**[6:18:04]** here instead of size column it's going  
**[6:18:06]** to be color  
**[6:18:08]** column like that perfect it's going to  
**[6:18:11]** be color ID copy to clipboard on delete  
**[6:18:14]** we're going to Target colors like that  
**[6:18:17]** and color deleted and make sure you  
**[6:18:19]** removed all colors whoops all products  
**[6:18:22]** using this color  
**[6:18:24]** first and the edit is going to match  
**[6:18:28]** colors instead of sizes perfect I think  
**[6:18:32]** that is it let's go ahead let's try and  
**[6:18:35]** update this so color ID is working the  
**[6:18:38]** update right here let's call this black  
**[6:18:40]** two and I don't know let's modify the  
**[6:18:42]** values a little bit and click save  
**[6:18:45]** changes and there we go it says it's  
**[6:18:47]** working let's go ahead and try and add  
**[6:18:50]** new so I'm going to add I don't know  
**[6:18:52]** random whatever x value we think of how  
**[6:18:55]** about something that doesn't look uh  
**[6:18:58]** dark okay something like this create  
**[6:19:01]** that there we go let's see if we can  
**[6:19:04]** delete it from here uh we can great  
**[6:19:08]** let's see if we can delete from here  
**[6:19:10]** delete we can do that as well so I'm  
**[6:19:13]** going to remove return my uh black right  
**[6:19:18]** here there we go and let's see if I can  
**[6:19:22]** uh of our API is working so I'm going to  
**[6:19:24]** try here it's working I'm going to go  
**[6:19:26]** ahead and copy the individual ID and  
**[6:19:30]** that is working as well great great job  
**[6:19:33]** you finished all fil all this left is to  
**[6:19:35]** create products and orders connect that  
**[6:19:38]** to stripe and we can start working on  
**[6:19:40]** the front end store now it's time to  
**[6:19:43]** create our product entity let's go ahead  
**[6:19:45]** and let's start by going into Prisma to  
**[6:19:48]** create that model first so I'm going to  
**[6:19:50]** collapse everything here I'm going into  
**[6:19:52]** my schema. Prisma and the same way I  
**[6:19:55]** added this models above I'm going to add  
**[6:19:57]** a new one called Product so let's go  
**[6:19:59]** ahead and write model product like this  
**[6:20:02]** it's going to have an ID which is a type  
**[6:20:04]** of string with a decorator ID and the  
**[6:20:08]** default of uyu ID like that besides that  
**[6:20:12]** it's also going to have a relation to  
**[6:20:13]** the store so we have to write store ID  
**[6:20:16]** which is a type of string and our  
**[6:20:18]** relation with the store like this add a  
**[6:20:21]** decorator relation and it's going to be  
**[6:20:23]** named store to product like that let's  
**[6:20:27]** go ahead and add some Fields inside so  
**[6:20:29]** I'm going to add the store ID field and  
**[6:20:32]** of course the references to the actual  
**[6:20:34]** ID of the store and before we move on of  
**[6:20:38]** course we have to create the equivalent  
**[6:20:40]** relation in the store model so let's go  
**[6:20:43]** ahead and find the store let's go ahead  
**[6:20:45]** and add products like this add the  
**[6:20:48]** product model make sure it's an array  
**[6:20:50]** and add the relation with store to  
**[6:20:53]** product like that and there we go the  
**[6:20:55]** errors are now gone and yes we have the  
**[6:20:57]** warning we're going to fix that later  
**[6:21:00]** but besides the relation to the store  
**[6:21:01]** we're also going to have a relation to  
**[6:21:03]** category so go head and write category  
**[6:21:06]** ID which is a string and a relation  
**[6:21:09]** category so go ahead and write the model  
**[6:21:11]** category and  
**[6:21:13]** relation is going to be category to  
**[6:21:16]** product like that with Fields category  
**[6:21:20]** ID and references ID like that so now we  
**[6:21:24]** have to go to the category and add that  
**[6:21:26]** very same relation so let's go ahead and  
**[6:21:29]** find our category there we go and I'm  
**[6:21:32]** going to go just below the billboard  
**[6:21:34]** right  
**[6:21:35]** here uh and I'm going to add products  
**[6:21:38]** like this which is going to be a type of  
**[6:21:40]** product  
**[6:21:41]** model which is an array and it's going  
**[6:21:44]** to have an relation uh called category  
**[6:21:47]** to product like that and there we go now  
**[6:21:50]** we connected our category model with our  
**[6:21:53]** product model right here perfect and  
**[6:21:56]** besides the uh store and category our  
**[6:22:00]** product is also going to have relations  
**[6:22:02]** with our filters but we're going to get  
**[6:22:04]** to that later now let's add some general  
**[6:22:07]** properties that product is going to have  
**[6:22:09]** so it's going to have a name which is a  
**[6:22:10]** type of string it's going to have a  
**[6:22:12]** price which is a decimal like that it's  
**[6:22:16]** going to have a Boolean is featured  
**[6:22:19]** which is going to be a type of Boolean  
**[6:22:21]** and it's going to have a default value  
**[6:22:23]** of  
**[6:22:24]** false then it's also going to have a  
**[6:22:26]** Boolean called is  
**[6:22:28]** archive which is a Boolean with the  
**[6:22:30]** default value of false as well we're  
**[6:22:34]** also have uh this filter relations that  
**[6:22:36]** I was talking about so let's go ahead  
**[6:22:38]** and create the size ID which is a string  
**[6:22:41]** and let's give it a size relation so we  
**[6:22:44]** use the size model at relation decorator  
**[6:22:48]** like that uh and no no name for this one  
**[6:22:52]** instead we're going to do Fields size ID  
**[6:22:56]** and references ID like that and  
**[6:22:58]** obviously we now have to do the same  
**[6:23:01]** thing uh in the size model so let's find  
**[6:23:03]** our size model right here so we have a  
**[6:23:07]** relation with the store what we have to  
**[6:23:09]** do now is add a relation with the  
**[6:23:11]** products so after this value right here  
**[6:23:13]** I'm just going to add products like that  
**[6:23:16]** I'm going to use the product model and  
**[6:23:17]** add an array and if we scroll down you  
**[6:23:20]** can see the error has gone away uh  
**[6:23:22]** perfect now that we have that we also  
**[6:23:25]** going to have to add the relation with  
**[6:23:27]** the color so in our product model I'm  
**[6:23:29]** going to add color ID which is a type of  
**[6:23:31]** a string and a relation to the color so  
**[6:23:34]** color color is going to have a relation  
**[6:23:38]** and it's going to have uh  
**[6:23:40]** Fields color ID and references ID and  
**[6:23:45]** now we have to add the very same  
**[6:23:47]** relation like we did here in the size so  
**[6:23:50]** you can just copy the products array  
**[6:23:52]** here and just add it after the value  
**[6:23:54]** here and there we go our errors are gone  
**[6:23:57]** but we still have some uh warnings we  
**[6:23:59]** have to resolve uh great before we wrap  
**[6:24:03]** this up we're going to have to create  
**[6:24:06]** another relation with this product it  
**[6:24:08]** since this is not going to have a single  
**[6:24:10]** image like billboard does for example  
**[6:24:12]** you can see with billboard we were able  
**[6:24:14]** to just add image URL and add a string  
**[6:24:17]** but our product is going to be able to  
**[6:24:19]** have multiple images so we have to  
**[6:24:21]** create a model for that as well so let's  
**[6:24:24]** go ahead and add that first so just  
**[6:24:26]** below the model product before we finish  
**[6:24:29]** it we're going to add model image like  
**[6:24:31]** this it's going to have an ID which is a  
**[6:24:33]** string with The Decorator ID and a  
**[6:24:35]** default value of uu ID like that and  
**[6:24:39]** it's going to have a product ID which is  
**[6:24:41]** a type of string and a product product  
**[6:24:45]** like this with a relation decorator it's  
**[6:24:48]** going to have Fields product ID and  
**[6:24:51]** references ID and one thing I'm also  
**[6:24:54]** going to add here is a special rule for  
**[6:24:57]** what happens with this image model once  
**[6:25:00]** product has been deleted since this is a  
**[6:25:02]** very specific case where we should be  
**[6:25:05]** able to delete our product even if we  
**[6:25:07]** have an existing image model which uses  
**[6:25:10]** that product otherwise any product we  
**[6:25:13]** create we wouldn't be able to delete  
**[6:25:15]** unless we actually deleted the image  
**[6:25:17]** from the database so now what we can do  
**[6:25:19]** is just on  
**[6:25:21]** delete Cascade like this so this is  
**[6:25:24]** going to allow us to delete this product  
**[6:25:27]** after it's been created and after the  
**[6:25:29]** relation with the image has been made so  
**[6:25:32]** now that we have this we can go back  
**[6:25:34]** uh into our product and we can add a  
**[6:25:38]** relation uh to the image so just after  
**[6:25:40]** my color right here in the product I'm  
**[6:25:42]** going to go ahead and add images to be  
**[6:25:45]** the image model and an array like that  
**[6:25:48]** and let's just wrap up the product  
**[6:25:49]** before we just add a couple of more  
**[6:25:51]** fields to the image model it's going to  
**[6:25:53]** have created ad which is the data time  
**[6:25:56]** uh type and a default value of now and  
**[6:26:00]** updated at which is a decorator updated  
**[6:26:03]** at like this  
**[6:26:05]** uh of course it's also a type of date  
**[6:26:07]** time there we go and now let's go back  
**[6:26:10]** in our image and let's finish this so in  
**[6:26:13]** my image I'm also going to have a URL  
**[6:26:15]** which is a type of string and create at  
**[6:26:18]** which is the date time with the value of  
**[6:26:21]** default of now and created sorry updated  
**[6:26:25]** at date  
**[6:26:29]** time with a updated at decorator like  
**[6:26:33]** this so let's go ahead and fix this  
**[6:26:35]** Warning by adding at at index open an  
**[6:26:38]** array and write product ID and we're  
**[6:26:40]** going to do the same thing here so we  
**[6:26:43]** have to fix the store ID category ID uh  
**[6:26:46]** size ID and the color ID so let's go  
**[6:26:49]** ahead and write at add index store ID  
**[6:26:53]** I'm going to duplicate this and add  
**[6:26:54]** category ID duplicate it again add the  
**[6:26:57]** size ID and color ID there we go now our  
**[6:27:01]** Prisma has no errors and no warnings  
**[6:27:05]** save the file and go ahead and shut down  
**[6:27:07]** your application and run npx Prisma  
**[6:27:10]** generate like this there we go now  
**[6:27:13]** that's added to our node modules and now  
**[6:27:15]** let's push that to Planet scale so npx  
**[6:27:17]** Prisma DB push like this and let's see  
**[6:27:20]** if we have any errors if maybe we're  
**[6:27:22]** going to have to reset the database no  
**[6:27:24]** great everything is fine and now feel  
**[6:27:26]** free to just npm run Dev again and  
**[6:27:29]** refresh uh your local host and now that  
**[6:27:32]** this is ready we can go ahead and go  
**[6:27:35]** inside our main navigation so inside  
**[6:27:37]** components inside main nav right here  
**[6:27:40]** I'm just going to copy the colors and  
**[6:27:42]** paste it below that so just uh just uh  
**[6:27:46]** before the settings and I'm going to  
**[6:27:48]** rename this routes to products like this  
**[6:27:51]** and the label is going to be products as  
**[6:27:54]** well perfect now what we have to create  
**[6:27:57]** is the actual route for the products  
**[6:28:00]** because if we click we get a  
**[6:28:02]** 404 let's go ahead head and I'm going to  
**[6:28:05]** copy uh the existing route that we have  
**[6:28:08]** so let's see which one uh is the closest  
**[6:28:11]** I think that we can actually go ahead  
**[6:28:13]** and use the Billboards because the  
**[6:28:14]** Billboards has a form which uses the  
**[6:28:17]** image upload and we're going to have  
**[6:28:19]** image upload uh in the product form as  
**[6:28:21]** well so I think this one is the closest  
**[6:28:24]** that we want for our products so go  
**[6:28:26]** ahead and copy this you're going to have  
**[6:28:27]** Billboards Billboards copy categories  
**[6:28:29]** colors settings and sizes and rename the  
**[6:28:32]** Billboards copy to products like that  
**[6:28:34]** and after you refresh your page you  
**[6:28:36]** should no longer have a 404 instead  
**[6:28:38]** products should lead to the very same  
**[6:28:40]** page as Billboards and now we're going  
**[6:28:42]** to go and slowly change everything we  
**[6:28:44]** need for it to successfully load the  
**[6:28:46]** products instead so first things first  
**[6:28:48]** let's rename this page to products page  
**[6:28:52]** like this okay now that that is done we  
**[6:28:56]** are not going to load Billboards instead  
**[6:28:58]** we're going to load products so we're  
**[6:29:00]** going to use await prism db. product  
**[6:29:03]** which we just push to the database and  
**[6:29:06]** instead of having just a where and just  
**[6:29:09]** an order I'm also going to add include  
**[6:29:12]** inside make sure you don't misspell  
**[6:29:16]** include like this and we're going to  
**[6:29:19]** include the category so write category  
**[6:29:21]** true we're going to include the size  
**[6:29:23]** relation and we're going to include the  
**[6:29:25]** color relation so we are including this  
**[6:29:28]** so we can access those individual models  
**[6:29:31]** in in a form of an object and then we  
**[6:29:33]** can display them in the table for  
**[6:29:35]** example I want to show that my product  
**[6:29:37]** has the color white something like that  
**[6:29:39]** so that's why we need to let's call that  
**[6:29:41]** populate that even though populate is  
**[6:29:44]** more of a at least I think more of a  
**[6:29:46]** mongodb thing even though we are using  
**[6:29:48]** MySQL I'm not sure what's to proper term  
**[6:29:51]** you can correct me in the comments uh if  
**[6:29:53]** you know what that is great and instead  
**[6:29:56]** of calling this formatted Billboards uh  
**[6:29:59]** we're going to call it formated products  
**[6:30:00]** but first let's fix the iteration here  
**[6:30:02]** so we're not iterating over Billboards  
**[6:30:04]** we are erting over this products right  
**[6:30:07]** here and we're not using formatt  
**[6:30:09]** Billboards we are using formatt products  
**[6:30:12]** like that which means we also have to  
**[6:30:15]** pass that to for now this thing called  
**[6:30:17]** billboard client which of course we're  
**[6:30:19]** going to rename to product client and  
**[6:30:21]** let's just fix the structure uh inside  
**[6:30:24]** of this so item id can stay the same  
**[6:30:26]** instead of label it's going to be name  
**[6:30:29]** and we're going to pass in a couple of  
**[6:30:31]** booleans so is featured  
**[6:30:34]** going to be item is featured same thing  
**[6:30:36]** for is archive is going to be item that  
**[6:30:39]** is archived like that now we're going to  
**[6:30:42]** use the price and for Price let's go  
**[6:30:45]** ahead and let's create another util in  
**[6:30:49]** uh in our a code Base called formater so  
**[6:30:52]** for now I'm going to just write item.  
**[6:30:54]** price inside and we're going to go ahead  
**[6:30:56]** and create a formater now for this  
**[6:30:58]** because I want my price to be formatted  
**[6:30:59]** in a nice way so I'm going to go ahead  
**[6:31:02]** and I'm going to find my uh lib folder  
**[6:31:06]** right here and I'm going to go inside  
**[6:31:08]** urals like this and I'm going to write  
**[6:31:11]** export con formatter to be equal to new  
**[6:31:16]** inl do number format I'm going to pass  
**[6:31:21]** in n- us like this I'm going to open an  
**[6:31:25]** object I'm going to choose the style of  
**[6:31:27]** currency and I'm going to pass the  
**[6:31:30]** currency to be us doll like like that  
**[6:31:34]** perfect and now I'm going to go back in  
**[6:31:37]** my page. DSX right  
**[6:31:39]** here where I have the formatted products  
**[6:31:43]** and I'm going to wrap this in that  
**[6:31:45]** formater so I'm going to write formater  
**[6:31:47]** which I can uh formater which I can  
**[6:31:49]** import from at/ lials like this so I'm  
**[6:31:53]** just going to move it right here with  
**[6:31:55]** Prisma and that I have this format I'm  
**[6:31:58]** going to say form. format and I'm going  
**[6:32:00]** to wrap the item uh that price but our  
**[6:32:04]** item. price is a type of decimal if you  
**[6:32:07]** remember in our schema Prisma that's  
**[6:32:10]** what we defined uh the price to be and  
**[6:32:13]** that is uh the way we can turn it into a  
**[6:32:15]** number is very easy just to number like  
**[6:32:18]** this and there we go the typescript  
**[6:32:19]** error has now been removed now let's get  
**[6:32:22]** our category so category is going to be  
**[6:32:25]** not the entire object but I'm just going  
**[6:32:26]** to use item. category. name like that  
**[6:32:30]** for the size same thing item. category.  
**[6:32:33]** name name and for the color I'm going to  
**[6:32:35]** use the value so that I have the hex  
**[6:32:38]** code so I can display the actual color  
**[6:32:40]** available so item. color. value there we  
**[6:32:45]** go and now let's go ahead and let's just  
**[6:32:47]** resolve this billboard column so instead  
**[6:32:49]** of billboard column it's obviously going  
**[6:32:51]** to be product column so let's go into uh  
**[6:32:54]** our components right here inside columns  
**[6:32:58]** and let's replace rename the billbo  
**[6:33:00]** column to product column like that  
**[6:33:04]** ID can stay the same label is actually  
**[6:33:07]** name like this price is a string because  
**[6:33:10]** we format it into a nice looking string  
**[6:33:13]** size is a string category is a string as  
**[6:33:17]** well color is a string and we also have  
**[6:33:21]** the is featured which is a Boolean and  
**[6:33:24]** is archived which is a Boolean as well  
**[6:33:28]** and now it's time to create uh the  
**[6:33:30]** actual um well how do we call this  
**[6:33:33]** actual columns matching this type so  
**[6:33:37]** accessor key is going to be name and the  
**[6:33:40]** header is going to be name like this  
**[6:33:43]** accessor key here uh well we're going to  
**[6:33:45]** add the created at last so you can  
**[6:33:47]** actually go ahead and insert an object  
**[6:33:49]** inside let's add the accessor key here  
**[6:33:52]** uh to be is archived that's the second  
**[6:33:54]** thing I want to show and the header is  
**[6:33:56]** going to be archived like this so you  
**[6:33:58]** can play around you can reorder this how  
**[6:34:01]** you want uh the second after the  
**[6:34:03]** archived I wanted to be is featured and  
**[6:34:06]** show whether this product is featured or  
**[6:34:10]** not uh then let's see what else do we  
**[6:34:13]** want so I just I'm just pasting this  
**[6:34:16]** don't be confused uh and then I have the  
**[6:34:19]** price we're going to display the price  
**[6:34:20]** I'm going to copy that and paste and the  
**[6:34:23]** next one is going to be category and I'm  
**[6:34:25]** going to display the  
**[6:34:27]** category so you can see how that is  
**[6:34:30]** appearing right here right and then I'm  
**[6:34:32]** going to go ahead and copy this again  
**[6:34:33]** again the next thing is going to be size  
**[6:34:36]** and give it a size header there we go  
**[6:34:39]** now we have the size and after that  
**[6:34:42]** let's go ahead uh and let's create a  
**[6:34:45]** color so I'm going to write color and  
**[6:34:48]** the header is going to be color like  
**[6:34:52]** this but uh our color is going to have a  
**[6:34:55]** special cell because I want to render a  
**[6:34:57]** little icon showing what color it is so  
**[6:35:00]** I'm going to write cell I'm going to  
**[6:35:02]** extract the row like this I'm going to  
**[6:35:04]** go ahead and write a div with the class  
**[6:35:07]** name of flex items D Center Gap dx-2  
**[6:35:11]** like that I'm going to render the row.  
**[6:35:14]** original. color like that and inside I'm  
**[6:35:18]** going to add a div which is going to be  
**[6:35:21]** a self-closing tag like this it's going  
**[6:35:23]** to have a class name of h-6 w-6 rounded  
**[6:35:28]** Das full and border and I Style with a  
**[6:35:33]** background color of row.  
**[6:35:37]** original. color like that perfect so you  
**[6:35:41]** might be wondering let's let me just  
**[6:35:43]** quickly go inside of my colors  
**[6:35:45]** components column so you can see here  
**[6:35:48]** I'm using value so how does that work  
**[6:35:50]** why do I have a value here well that's  
**[6:35:53]** because that's the way I formatted my  
**[6:35:55]** colors here see I use value as item.  
**[6:35:58]** value but in the page for my products  
**[6:36:00]** right here the color is still item.  
**[6:36:03]** color. value but I mapped it to color  
**[6:36:06]** because I just want to worked with color  
**[6:36:08]** like that and then when I have the color  
**[6:36:11]** in my colums I also have to use that  
**[6:36:13]** very same field so if you perhaps notice  
**[6:36:16]** the difference and are wondering hey why  
**[6:36:18]** are you doing that well that's the  
**[6:36:19]** reason why the created ad can stay the  
**[6:36:21]** same and the sell actions are going to  
**[6:36:23]** be fixed later so just save this file  
**[6:36:25]** make sure you rename this to product  
**[6:36:27]** colum and let's go inside our page. DSX  
**[6:36:30]** back again and let's remove this  
**[6:36:32]** billboard column with product column  
**[6:36:35]** like this perfect and now let's go ahead  
**[6:36:40]** uh and let's change this billboard  
**[6:36:42]** client so first I'm going to go ahead  
**[6:36:45]** and go inside the client right here I'm  
**[6:36:47]** going to rename this billboard column to  
**[6:36:49]** product column like that and I'm going  
**[6:36:53]** to rename the build the instances of  
**[6:36:55]** billboard client to product client like  
**[6:36:59]** that and then I have to go back in my  
**[6:37:01]** page. DSX and add product client from  
**[6:37:05]** the import and actually render that here  
**[6:37:09]** so just like we did for our previous  
**[6:37:11]** entities now let's go ahead and let's  
**[6:37:13]** see everything we have to change uh  
**[6:37:15]** inside of this client right here so  
**[6:37:17]** instead of billboards it's going to be  
**[6:37:19]** products like that and it's going to say  
**[6:37:21]** manage products for your store the  
**[6:37:24]** router. push for the new one is going to  
**[6:37:26]** be slash products like that and API  
**[6:37:30]** calls for products entity name is  
**[6:37:33]** products and entity ID is product ID  
**[6:37:37]** there we go so now we have our products  
**[6:37:40]** looking like something and now of course  
**[6:37:43]** we have to create the actual form so  
**[6:37:46]** let's go ahead uh and let's do that now  
**[6:37:50]** so we have to go into our app folder  
**[6:37:53]** into the dashboard store ID routes  
**[6:37:56]** products and let's rename this billboard  
**[6:37:58]** ID to product ID like that and inside  
**[6:38:03]** inside page. DSX it's not going to be  
**[6:38:06]** called  
**[6:38:08]** buildbest it it's going to be called  
**[6:38:11]** Product page like this and the  
**[6:38:13]** parameters are not going to be billboard  
**[6:38:15]** ID but they're going to be product ID  
**[6:38:17]** meaning that we are not going to fetch  
**[6:38:19]** the billboard but the product using  
**[6:38:21]** prism tb. product. find unique uh like  
**[6:38:25]** that but I'm also going to include  
**[6:38:28]** something here because remember we are  
**[6:38:30]** having an array of images which are  
**[6:38:32]** separate model model so if we want to  
**[6:38:35]** load the URL of those images and not  
**[6:38:37]** just an array of IDs we have to add  
**[6:38:40]** images through inside this include  
**[6:38:43]** object right here and then we can pass  
**[6:38:45]** this product right here and of course  
**[6:38:47]** that gets the error because it's not the  
**[6:38:49]** type of data that we are expecting so  
**[6:38:52]** now what I want to do is I want to  
**[6:38:53]** rename this billboard form input and  
**[6:38:56]** this billboard form component into  
**[6:38:57]** product form so inside the components  
**[6:39:00]** I'm going to rename the billboard form  
**[6:39:01]** to product Dash form I'm going back into  
**[6:39:04]** page. TSX you can see it automatically  
**[6:39:07]** fixed my import so if you hasn't go  
**[6:39:09]** ahead and fix it and save the file and  
**[6:39:11]** now let's go inside the product form and  
**[6:39:14]** I'm going to go ahead and as always  
**[6:39:17]** change all instances of billboard form  
**[6:39:19]** so 1 2 3 4 five 6 right here and change  
**[6:39:25]** that to product form like that and now  
**[6:39:29]** we can go back inside page. DSX and fix  
**[6:39:32]** the input to be product form and there  
**[6:39:35]** we go so the only error is the type  
**[6:39:37]** error let's go inside the product form  
**[6:39:39]** and resolve uh that now so uh our  
**[6:39:43]** product form props it's not going to be  
**[6:39:46]** a simple product like this because we  
**[6:39:49]** are populating the images so what we  
**[6:39:51]** have to do obviously first import this  
**[6:39:53]** product uh from Prisma and you can  
**[6:39:55]** remove the billboard import like  
**[6:39:58]** this and now let's go ahead uh and we  
**[6:40:02]** have to extend this product a little bit  
**[6:40:04]** so I'm going to go ahead and add an add  
**[6:40:06]** sign like this I'm going to open uh an  
**[6:40:10]** object and I'm going to write images and  
**[6:40:13]** the image is going to be a type of image  
**[6:40:16]** from Prisma client and it's going to be  
**[6:40:18]** a type of array so I imported image uh  
**[6:40:21]** alongside product from the Prisma client  
**[6:40:23]** and there we go that is the proper uh  
**[6:40:25]** type now and now what we have to do is  
**[6:40:28]** obviously we have to resolve the default  
**[6:40:30]** values here so the default values are  
**[6:40:33]** going to be either initial data or this  
**[6:40:36]** right here so instead of label it's  
**[6:40:37]** going to be uh name instead of image URL  
**[6:40:41]** uh we're going to use images which are  
**[6:40:43]** going to be an empty array at the  
**[6:40:45]** beginning price by default is going to  
**[6:40:47]** be zero category ID is going to be empty  
**[6:40:50]** like this let's see what else color ID  
**[6:40:54]** is also going to be empty size ID is  
**[6:40:57]** also going to be empty is featured is  
**[6:41:01]** going to be false by default and is AR  
**[6:41:03]** is going to be false by default as well  
**[6:41:06]** and now we also have to resolve that  
**[6:41:08]** very same thing inside Zod so change the  
**[6:41:12]** label to be name uh change the images  
**[6:41:16]** are it's not going to be z. string it's  
**[6:41:17]** going to be z. object like that it's  
**[6:41:20]** going to be URL inside which takes z.  
**[6:41:24]** string and that whole thing is going to  
**[6:41:27]** be an array and then let's add the price  
**[6:41:30]** so you might be thinking oh it's just Z  
**[6:41:33]** number but since we're working with the  
**[6:41:35]** decimal uh and we have to add Z do curse  
**[6:41:39]** I actually Co like this I'm not even  
**[6:41:43]** sure how to spell it uh like this and  
**[6:41:46]** make it at least one like that and  
**[6:41:50]** category ID is going to be z. string do  
**[6:41:54]** at least one besides category ID we're  
**[6:41:57]** also going to have color ID copy that  
**[6:42:01]** and do the same thing for size ID and we  
**[6:42:04]** also have the is featured which is z.  
**[6:42:06]** bullion like this. default. false and  
**[6:42:10]** it's going to be optional so our uh  
**[6:42:13]** schema can work properly and is archived  
**[6:42:17]** like the uh is the very same thing and  
**[6:42:20]** there we go now we should not have any  
**[6:42:21]** errors here but we still do so let me  
**[6:42:25]** just go ahead and see what's going on  
**[6:42:26]** with that so what we have to do is we  
**[6:42:30]** have to modify this initial data just a  
**[6:42:32]** little bit so instead of usually just  
**[6:42:35]** adding uh the initial data I'm also  
**[6:42:37]** going to do a little uh I'm going to add  
**[6:42:39]** a question mark here like this and I'm  
**[6:42:43]** going to open an object inside and I'm  
**[6:42:46]** going to spread the initial data inside  
**[6:42:49]** like this and let's just quickly replace  
**[6:42:51]** this pipe pipe with this so we have a  
**[6:42:55]** proper uh question mark and else here  
**[6:42:58]** and I'm going to modify the price of the  
**[6:43:01]** initial data to be par  
**[6:43:04]** float uh string initial data question  
**[6:43:08]** mark. price and there we go now our  
**[6:43:11]** errors are gone so if we have the  
**[6:43:13]** initial data in that case we reuse the  
**[6:43:16]** entire initial data but we have to  
**[6:43:18]** modify a price a little bit because in  
**[6:43:21]** Prisma and MySQL that's a type of  
**[6:43:23]** decimal but here it has to be a float so  
**[6:43:26]** we have to play around with formatting a  
**[6:43:28]** little bit just make sure you replace  
**[6:43:29]** this into a proper uh I cannot remember  
**[6:43:33]** what the name of this sign I'm sorry  
**[6:43:35]** let's call it double dot so just make  
**[6:43:37]** sure you replace the pipe pipe with the  
**[6:43:39]** double dot right here uh great now that  
**[6:43:43]** we have that as always we're going to  
**[6:43:45]** resolve the onsubmit and on delete later  
**[6:43:47]** and I'm going to click add new here in  
**[6:43:49]** the products just to see what I'm seeing  
**[6:43:52]** there we go so let's go ahead and let's  
**[6:43:54]** now uh change these titles right here so  
**[6:43:56]** instead of addit billboard and create  
**[6:43:58]** billboard and all of this description is  
**[6:44:00]** going to mention a product and the tost  
**[6:44:03]** message is going to be product created  
**[6:44:06]** like that perfect and now we can go  
**[6:44:09]** ahead and we can actually modify uh our  
**[6:44:13]** form so I'm going to go ahead and find  
**[6:44:16]** our images first let's go ahead and  
**[6:44:18]** resolve that so instead of background  
**[6:44:20]** image it's going to be images like this  
**[6:44:23]** the name is also going to be images like  
**[6:44:26]** this now the value is going to be a  
**[6:44:28]** little bit different so what we're going  
**[6:44:30]** to do instead of having this ter we're  
**[6:44:33]** going to have field value. map we're  
**[6:44:35]** going to get the individual image and  
**[6:44:37]** we're going to just return image. URL  
**[6:44:39]** because we're working with an array of  
**[6:44:41]** images so the value has to be an array  
**[6:44:44]** of strings that's what image URL expects  
**[6:44:47]** if you hover here see it expects an  
**[6:44:48]** array of strings so that's what we are  
**[6:44:50]** doing we are iterating over our current  
**[6:44:52]** images which have been loaded or an  
**[6:44:54]** empty array if we are using the default  
**[6:44:56]** values and we are just passing in the  
**[6:44:58]** URL string now let's see what we have to  
**[6:45:00]** modify with the on change right here so  
**[6:45:03]** the on change gets the URL we're going  
**[6:45:05]** to call the field on change like this  
**[6:45:07]** and instead what I'm going to do is I  
**[6:45:09]** want to add this URL to the existing uh  
**[6:45:13]** to the existing values so I'm going to  
**[6:45:14]** spread the existing values using field.  
**[6:45:17]** value not values and I'm going to add an  
**[6:45:19]** object URL like that and for the on  
**[6:45:23]** remove I also need the URL here and I'm  
**[6:45:26]** going to call the on change again and  
**[6:45:28]** what I'm going to do is I'm going to  
**[6:45:29]** iterate uh over the field values again  
**[6:45:32]** but I'm going to filter it out so I'm  
**[6:45:34]** going to spread the field. value. filter  
**[6:45:38]** I'm going to get the current image that  
**[6:45:41]** we are iterating over and we going to  
**[6:45:42]** check if the current. URL is not equal  
**[6:45:45]** to the URL passed from this Arrow  
**[6:45:48]** function right here and that should uh  
**[6:45:52]** resolve our images let's just go ahead  
**[6:45:54]** I'm going to refresh one more time and  
**[6:45:56]** let's try and see if this works so I'm  
**[6:45:59]** going to go to my desktop let's see I  
**[6:46:01]** have some uh shirts right here so I'm  
**[6:46:03]** going to add this too and I am expecting  
**[6:46:07]** that two of this will be rendered now in  
**[6:46:09]** this field let's check if that is  
**[6:46:13]** correct I'm going to click done uh there  
**[6:46:16]** we go and if I click remove on this one  
**[6:46:18]** it should only remove that one and if I  
**[6:46:20]** click remove here it removes all of them  
**[6:46:22]** perfect that's exactly what we want so  
**[6:46:25]** now let's continue and let's change this  
**[6:46:27]** uh label field right here to be name  
**[6:46:31]** field and it's going to say name like  
**[6:46:34]** this and this is going to be product  
**[6:46:36]** name like that there we go and now that  
**[6:46:40]** we have that uh we have to add select  
**[6:46:43]** options uh for our categories but before  
**[6:46:46]** that let's actually go ahead and I'm  
**[6:46:49]** going to copy this entire form field  
**[6:46:51]** here I'm going to paste it like this so  
**[6:46:54]** now we're going to have two of those and  
**[6:46:55]** I'm going to change this pasted one to  
**[6:46:57]** be price like that and the form label is  
**[6:47:00]** going to be price as well the this is  
**[6:47:03]** going to be instead of product price  
**[6:47:05]** let's write something like 9.99 so we  
**[6:47:07]** indicate what has to be passed in here  
**[6:47:10]** and let's give this input a type of  
**[6:47:12]** number like that so we can only work  
**[6:47:15]** with numbers perfect and now what I want  
**[6:47:18]** to do is I want to go inside of my  
**[6:47:20]** category so go inside categories  
**[6:47:23]** category the components category form  
**[6:47:26]** and we're just going to copy and paste  
**[6:47:28]** this form field which works with select  
**[6:47:31]** Fields right here so that that's uh what  
**[6:47:33]** I want inside so I'm going to go ahead  
**[6:47:36]** and I'm going to copy this uh entire  
**[6:47:38]** form uh this entire form field right  
**[6:47:42]** here so let's go ahead and do that go  
**[6:47:44]** back in the product form and after the  
**[6:47:47]** price go ahead and paste this entire  
**[6:47:51]** thing and instead of having uh the  
**[6:47:53]** billboard ID first we're going to do the  
**[6:47:55]** color ID uh sorry the category ID so  
**[6:47:58]** we're going to choose the category for  
**[6:48:00]** this product we have to import the  
**[6:48:02]** select so go ahead to the top and you  
**[6:48:05]** can just add import select from at/  
**[6:48:09]** components  
**[6:48:11]** SL  
**[6:48:13]** ui/ select like that let's go back down  
**[6:48:17]** to our select we also have to import the  
**[6:48:19]** select  
**[6:48:20]** trigger so we can add that we also need  
**[6:48:23]** to select value we need to select  
**[6:48:26]** actually let's just basically fix all of  
**[6:48:29]** the errors so we have the select content  
**[6:48:31]** and select item so I'm going to add  
**[6:48:33]** those as well select content select item  
**[6:48:37]** like that let's see what else we have  
**[6:48:40]** okay and this is what we have to replace  
**[6:48:42]** from Billboards to categories but let me  
**[6:48:45]** just show you everything I've added here  
**[6:48:47]** so I've added the select select trigger  
**[6:48:49]** select value select content and select  
**[6:48:53]** item like this perfect and now if I save  
**[6:48:57]** we're going to get an error because  
**[6:48:58]** Billboards does not exist because we  
**[6:49:00]** won't be working with Billboards instead  
**[6:49:02]** we're going to to be working with  
**[6:49:04]** categories we don't have categories yet  
**[6:49:06]** so the C so the error is going to stay  
**[6:49:08]** but I'm going to modify this to category  
**[6:49:10]** and I'm going to go ahead and use the  
**[6:49:13]** category ID category ID here and I'm not  
**[6:49:16]** going to use category label I'm going to  
**[6:49:17]** use category name because category does  
**[6:49:19]** not have a label now let's go ahead and  
**[6:49:22]** fix this right here so what we have to  
**[6:49:24]** do is we have to go back in the page  
**[6:49:27]** that holds this form right here so the  
**[6:49:29]** server component where we load our  
**[6:49:31]** initial product and I'm going to go  
**[6:49:33]** ahead and call the categories so const  
**[6:49:36]** categories are going to be equal await  
**[6:49:38]** Prisma db. category. find many like that  
**[6:49:42]** and I want to find all categories inside  
**[6:49:46]** this store ID so along side our product  
**[6:49:50]** ID being in the params we also have to  
**[6:49:52]** add the store ID which is a type of a  
**[6:49:54]** string like that and we have it because  
**[6:49:56]** all of our routes are inside the store  
**[6:49:58]** ID great and now we can just write store  
**[6:50:01]** ID to be params store ID there we go and  
**[6:50:05]** besides categories we are also going to  
**[6:50:07]** need to call all sizes so let's go ahead  
**[6:50:09]** and do sizes like that and copy and  
**[6:50:13]** paste this one more time and do the same  
**[6:50:15]** thing for colors so Prisma db. color  
**[6:50:19]** there we go and now we're going to use  
**[6:50:21]** these three and pass them to this uh  
**[6:50:24]** client component which is our form so  
**[6:50:27]** besides initial data we're going to pass  
**[6:50:28]** in the  
**[6:50:30]** categories we're going to pass in the  
**[6:50:32]** colors  
**[6:50:34]** and we're going to pass in the  
**[6:50:35]** sizes there we go and now we have to fix  
**[6:50:38]** that uh in our types of the product form  
**[6:50:41]** so let's go back in my product form I'm  
**[6:50:44]** going to go all the way to the top and  
**[6:50:45]** find my typings and after this initial  
**[6:50:49]** data I'm going to add categories to be  
**[6:50:52]** category from Prisma client and it's an  
**[6:50:54]** array I'm going to have  
**[6:50:56]** colors so color from Prisma client it's  
**[6:51:00]** an array as well and sizes so size type  
**[6:51:03]** from Prisma client and it's an array  
**[6:51:05]** make sure you've added uh all of those  
**[6:51:07]** here so category color image product and  
**[6:51:10]** size from Prisma client and after you've  
**[6:51:12]** added this types we also have to  
**[6:51:15]** destructure them in the props so  
**[6:51:17]** categories colors and sizes there we  
**[6:51:22]** go and now you can see that my error is  
**[6:51:25]** gone right here and let's just change  
**[6:51:28]** this so I'm back here with the name  
**[6:51:30]** category ID the select form field which  
**[6:51:33]** I copied from the billboard sorry from  
**[6:51:35]** the category let's change the form label  
**[6:51:37]** to be category here and let's change  
**[6:51:39]** this to select a category like that and  
**[6:51:41]** let's see if when I select there we go  
**[6:51:43]** my category is shoes but if I go in my  
**[6:51:46]** existing categories and let's go ahead  
**[6:51:48]** and try and create a new one just to  
**[6:51:50]** demonstrate so besides shoes I'm also  
**[6:51:52]** going to have glasses for example I'm  
**[6:51:54]** going to choose a random billboard and  
**[6:51:56]** create this and now if I go back in my  
**[6:51:58]** products and create new right here there  
**[6:52:01]** we go I have either glass classes or  
**[6:52:03]** shoes to choose for my product category  
**[6:52:05]** which is exactly what we wanted great so  
**[6:52:09]** now that we have the category setup we  
**[6:52:11]** can just copy this entire form field  
**[6:52:14]** right here and just paste it below save  
**[6:52:18]** and there we go now we have category  
**[6:52:19]** again and we're going to change this one  
**[6:52:22]** to be size ID and the label is going to  
**[6:52:25]** be size this is going to be select a  
**[6:52:28]** size like that and instead of iterating  
**[6:52:31]** over category is we are going to iterate  
**[6:52:34]** over sizes like that and let's see if we  
**[6:52:37]** have to modify this so we have in  
**[6:52:39]** instead of category uh we're going to  
**[6:52:41]** call all of this size like that so let's  
**[6:52:44]** see if that works fine we have medium  
**[6:52:46]** and we have large perfect that's exactly  
**[6:52:48]** what we want and we have to copy it one  
**[6:52:51]** more time for our colors so just paste  
**[6:52:54]** it right here and call this color  
**[6:52:57]** ID give the form label a color value  
**[6:53:01]** select a color like that and we are  
**[6:53:03]** iterating over colors so replace this  
**[6:53:06]** parameter to color as well there we go  
**[6:53:11]** so now we can choose the color to be  
**[6:53:12]** black perfect and now that this is done  
**[6:53:16]** uh what we have to do oh my apologies we  
**[6:53:19]** are not done uh so we have two more  
**[6:53:21]** fields we have the is featured and is  
**[6:53:24]** archived and for that we have to add a  
**[6:53:26]** check box so let's go to shaten UI uh  
**[6:53:29]** let's go ahead and let's find the comp  
**[6:53:32]** components so let me just see where the  
**[6:53:34]** components here they are okay and find  
**[6:53:38]** the checkbox component so go ahead and  
**[6:53:41]** add this npx sheni at latest at checkbox  
**[6:53:45]** I'm going to go ahead and do that so I'm  
**[6:53:47]** going to shut down my application paste  
**[6:53:50]** this so npx shat cn- at latest add  
**[6:53:54]** checkbox and press enter and confirm the  
**[6:53:59]** installation wait a couple of seconds  
**[6:54:01]** and then we can uh rerun our application  
**[6:54:04]** again so let's go ahead and run mpm run  
**[6:54:08]** Dev there we go go ahead and refresh  
**[6:54:11]** your application and I'm going to pause  
**[6:54:14]** the video until my site is rendered so  
**[6:54:16]** you can see clearly what I'm doing in  
**[6:54:18]** real time there we go and okay what  
**[6:54:21]** we're going to do now is we're going to  
**[6:54:23]** go uh just below this form field and  
**[6:54:26]** let's actually go ahead and let's copy  
**[6:54:27]** one form field so we speed up the  
**[6:54:29]** process so I'm going to copy this form  
**[6:54:30]** field for price because it looks Fair  
**[6:54:32]** really simple it just has an input and  
**[6:54:34]** I'm going to paste it after the size ID  
**[6:54:36]** form field sorry after the color ID so  
**[6:54:39]** the last one like this so if I save this  
**[6:54:42]** right now you should have the price here  
**[6:54:45]** uh of course we're going to change this  
**[6:54:47]** to something else so instead of the name  
**[6:54:49]** price it's going to be is featured like  
**[6:54:52]** that and now what I'm going to do is I'm  
**[6:54:54]** going to actually remove everything  
**[6:54:56]** inside and just going to leave the form  
**[6:54:58]** item and I'm going to go ahead and give  
**[6:55:00]** it some class names so I'm going to  
**[6:55:02]** write class name to be Flex Flex D row  
**[6:55:05]** items D start space- x-3 space- y- Z  
**[6:55:11]** rounded DMD border and  
**[6:55:14]** p- 4 and I'm going to save that and you  
**[6:55:17]** can see how now this looks like a little  
**[6:55:20]** box so I'll just expand this a little  
**[6:55:22]** bit so you can see uh the entire thing  
**[6:55:24]** Flex Flex row item start space- x-3  
**[6:55:28]** space- y-0 rounded in the border and  
**[6:55:31]** padding for on all sizes sides sorry and  
**[6:55:35]** now let's add the form control which we  
**[6:55:37]** already have and now let's add our  
**[6:55:40]** checkbox which you can import from s/  
**[6:55:42]** components UI checkbox and it is a  
**[6:55:45]** self-closing tag so just make sure  
**[6:55:47]** you've imported that uh right here okay  
**[6:55:50]** now that we have the  
**[6:55:51]** checkbox let's go ahead and give it a  
**[6:55:54]** checked value of field. value which is a  
**[6:55:57]** Boolean and let's do unchecked change to  
**[6:56:00]** be field. unchange uh like this and  
**[6:56:03]** here's the thing so there is an error  
**[6:56:05]** happening here because um well the types  
**[6:56:09]** for this are not compatible and I filed  
**[6:56:12]** an issue uh on this in Shad cnii library  
**[6:56:15]** and I got a response that this is  
**[6:56:16]** actually an issue with react hook form  
**[6:56:19]** so uh the way uh one thing I noticed is  
**[6:56:23]** that this still works as intended  
**[6:56:25]** regardless of the fact that it's  
**[6:56:27]** throwing a type error meaning that no  
**[6:56:28]** functionality is affected at least in my  
**[6:56:30]** case so what you can do is add a comment  
**[6:56:33]** uh ts- ignore uh actually make sure to  
**[6:56:37]** add this comment because otherwise you  
**[6:56:39]** won't be able to deploy with an error  
**[6:56:41]** great and below this form control go  
**[6:56:43]** ahead and add a div here with a class  
**[6:56:45]** name of  
**[6:56:47]** space dy-1 and leading dnone like here  
**[6:56:52]** add a form label inside featured like  
**[6:56:57]** that and a form description right here  
**[6:57:00]** and here I'm going to describe what's  
**[6:57:01]** going to happen happen once this is  
**[6:57:03]** checked so this product will appear on  
**[6:57:06]** the homepage like that there we go so  
**[6:57:09]** now I have a better description on what  
**[6:57:11]** happens once I click check right here  
**[6:57:15]** perfect now let's go ahead and we have  
**[6:57:17]** to copy this entire form filled one more  
**[6:57:20]** time for our is archived uh Boolean so  
**[6:57:24]** change this is featured to is archived  
**[6:57:27]** of course make sure this is the copied  
**[6:57:29]** one so you still need to have the is  
**[6:57:30]** featured one uh let's go ahead and  
**[6:57:32]** change the form label here to  
**[6:57:35]** archived and we're going to change the  
**[6:57:37]** description to this product will not  
**[6:57:40]** appear anywhere in the store like that  
**[6:57:45]** there we go so we finished the form for  
**[6:57:47]** our product and now we have to change  
**[6:57:49]** the APA  
**[6:57:51]** routes so let's go ahead uh and let's go  
**[6:57:54]** the onsubmit  
**[6:57:56]** first so first things first we're  
**[6:57:58]** changing this to Billboards to products  
**[6:58:01]** and param is using the product ID  
**[6:58:04]** instead of billboard ID and the rou that  
**[6:58:07]** push is going to products not Billboards  
**[6:58:10]** like that uh now we have to do the same  
**[6:58:13]** thing for the on delete so it's going to  
**[6:58:15]** be slash  
**[6:58:17]** products and product ID same thing for  
**[6:58:21]** the redirector slash products like that  
**[6:58:25]** so multiple products products here  
**[6:58:27]** perfect and it's going to be product  
**[6:58:29]** deleted and if we cannot delete the  
**[6:58:32]** product uh well we can just write  
**[6:58:35]** something went wrong like that there we  
**[6:58:39]** go and now what we have to do is we  
**[6:58:41]** actually have to create uh the routes  
**[6:58:43]** for this let's go ahead and let's copy  
**[6:58:46]** one of the existing API routes now so  
**[6:58:49]** I'm going in my app folder inside API  
**[6:58:52]** inside store ID and let's go ahead and  
**[6:58:54]** let's copy the Billboards for example  
**[6:58:57]** and let's rename that to  
**[6:59:00]** products like that not going to expand  
**[6:59:02]** this because we're going to be working  
**[6:59:03]** with code now so first as always let's  
**[6:59:06]** resolve the global products. route TS  
**[6:59:09]** file right here so first thing let's  
**[6:59:13]** change the body we're not going to need  
**[6:59:14]** the label and image URL instead we're  
**[6:59:17]** going to work with name price category  
**[6:59:20]** ID color ID size ID images is featured  
**[6:59:26]** and is archived like that so we have to  
**[6:59:29]** do the changes uh sorry we have to the  
**[6:59:32]** checks for all of those so first let's  
**[6:59:34]** do the name if there is no name in that  
**[6:59:36]** case name is required if there is uh no  
**[6:59:39]** price in that case of course price is  
**[6:59:43]** required let's go ahead and copy this so  
**[6:59:46]** if there is no category ID in that case  
**[6:59:50]** category uh ID is required like that  
**[6:59:55]** same thing is going to be for size so  
**[6:59:58]** size ID is required whoops not size but  
**[7:00:02]** size ID like that and same thing for  
**[7:00:06]** color ID so color ID is required like  
**[7:00:12]** that and we're not going to check for is  
**[7:00:13]** featured and is archived um  
**[7:00:16]** because well they can be false right if  
**[7:00:19]** nothing has been sent from them that  
**[7:00:21]** means it's false by default it has a  
**[7:00:23]** default value in schema Prisma uh great  
**[7:00:27]** and one more thing I want to check of  
**[7:00:29]** course is for the images so after the  
**[7:00:31]** name I'm also going to check for the  
**[7:00:33]** images so if there are no images at all  
**[7:00:36]** or if we passed in an empty array of  
**[7:00:40]** images uh in that case so just make sure  
**[7:00:43]** you put the exclamation point here uh at  
**[7:00:45]** the images length so if the length is  
**[7:00:48]** negative then this is going to work in  
**[7:00:50]** that case return new next response  
**[7:00:53]** images are required and give it a status  
**[7:00:57]** of  
**[7:00:58]** 400 like that uh perfect and now now we  
**[7:01:02]** can go ahead go all the way down so this  
**[7:01:04]** stays the same this authorization part  
**[7:01:07]** stays the same as well and instead of  
**[7:01:09]** creating the billboard we are creating  
**[7:01:10]** the product with the Prisma DB product.  
**[7:01:13]** create and the data we are passing  
**[7:01:15]** inside is going to be name uh is going  
**[7:01:18]** to be price it's going to be is featured  
**[7:01:21]** is archived uh it's going to have  
**[7:01:24]** category ID it's going to have color ID  
**[7:01:27]** size ID store ID oh we already have the  
**[7:01:30]** store ID like here so after the store ID  
**[7:01:34]** let's go ahead and add the images but  
**[7:01:36]** images are a separate model so we can  
**[7:01:38]** just pass in the images instead we're  
**[7:01:40]** going to write images we're going to  
**[7:01:42]** open an object and write create  
**[7:01:44]** many we're going to add the data open an  
**[7:01:47]** array and we're going to spread the  
**[7:01:49]** array of images which we will send so  
**[7:01:52]** images. map get the current image the  
**[7:01:55]** current image type is going to be an  
**[7:01:57]** object which has an URL of string and  
**[7:01:59]** we're just going to return that image so  
**[7:02:01]** this way we fixed the typescript error  
**[7:02:04]** and just pass in that uh in next  
**[7:02:06]** response and change this to products  
**[7:02:10]** underscore poost like that and now let's  
**[7:02:12]** go ahead and let's resolve our get  
**[7:02:14]** function here so uh it's going to have  
**[7:02:18]** the store idea this is fine this is fine  
**[7:02:20]** but uh it's going to work a little bit  
**[7:02:22]** different so our get route for products  
**[7:02:24]** is going to be used heavily on the front  
**[7:02:26]** end side so I want to give it filters so  
**[7:02:28]** that we can only uh load products for  
**[7:02:31]** this specific category ID for that  
**[7:02:33]** specific uh color ID size ID and stuff  
**[7:02:36]** like that and of course the featured  
**[7:02:38]** flag and the archived flag so let's go  
**[7:02:40]** ahead and write  
**[7:02:43]** const D structure search params from new  
**[7:02:47]** URL request.url like that and then let's  
**[7:02:52]** get the category ID from search par.  
**[7:02:55]** getet category ID make sure you don't  
**[7:02:58]** misspell that uh pipe pipe undefined  
**[7:03:01]** find if it's not inside go ahead and  
**[7:03:04]** copy that and replace this with color ID  
**[7:03:07]** copy that as well and replace it with  
**[7:03:09]** size ID and now we're going to get to  
**[7:03:11]** the featured so you can copy it again  
**[7:03:13]** and just say is featured search params  
**[7:03:16]** is featured like that and you don't need  
**[7:03:20]** this pipe pipe for that one perfect and  
**[7:03:22]** now let's go ahead and let's write uh uh  
**[7:03:27]** products here instead so Prisma to be.  
**[7:03:29]** product. find many like that  
**[7:03:32]** and let's also send back the products  
**[7:03:35]** now we're going to modify this where so  
**[7:03:36]** yes it's going to have the store ID it's  
**[7:03:38]** also going to have a category ID if one  
**[7:03:40]** has been passed it's going to have the  
**[7:03:42]** color ID if that's what we want to  
**[7:03:44]** filter by same with size ID and then for  
**[7:03:47]** is featured we're going to use if is  
**[7:03:49]** featured has been passed in that case  
**[7:03:51]** we're going to say true otherwise  
**[7:03:53]** undefined so we don't want to write  
**[7:03:55]** explicitly false we have to use  
**[7:03:57]** undefined so it completely ignores this  
**[7:03:59]** filter if that's what we want  
**[7:04:02]** and is archived is always going to be  
**[7:04:04]** false so we never want to load back  
**[7:04:07]** products which have been archived in our  
**[7:04:09]** store and we also have to include all of  
**[7:04:12]** these relations so it can properly be  
**[7:04:14]** displayed on the front end so images are  
**[7:04:15]** going to be true category is going to be  
**[7:04:18]** true as well color is going to be true  
**[7:04:21]** size is going to be true like that and  
**[7:04:24]** we're also going to order by created at  
**[7:04:29]** descending so we always load the newest  
**[7:04:32]** ones and change this of course to  
**[7:04:34]** products get there we go so we now  
**[7:04:37]** finished that and now we have to do the  
**[7:04:39]** same thing inside billboard ID so just  
**[7:04:41]** rename this to product ID and go ahead  
**[7:04:45]** and go uh  
**[7:04:47]** inside in here first let's resolve the  
**[7:04:49]** get function so instead of billboard ID  
**[7:04:52]** it's going to have product ID if there  
**[7:04:54]** is no params product ID in that case  
**[7:04:57]** product ID is required we are not  
**[7:04:59]** fetching the billboard but the product  
**[7:05:00]** so I wait Prisma db. productfind unique  
**[7:05:04]** using the product ID and of course we  
**[7:05:07]** have to include the images because again  
**[7:05:11]** on the front end we want to display  
**[7:05:12]** those URLs same for category so we can  
**[7:05:16]** display the name of the category same  
**[7:05:18]** for the size and for the color like that  
**[7:05:21]** and then we can safely pass in the  
**[7:05:23]** product uh and just rename this to  
**[7:05:26]** product get like that perfect and now  
**[7:05:30]** let's go ahead and let's resolve our  
**[7:05:33]** patch function so uh let's go ahead back  
**[7:05:36]** in in our route. here and let's first  
**[7:05:39]** copy this body object so we don't have  
**[7:05:41]** to repeat that so I'm going to replace  
**[7:05:43]** that in the patch function here there we  
**[7:05:46]** go so now this is what I get from uh my  
**[7:05:49]** my body I'm going to remove this inside  
**[7:05:52]** like that and I'm going to go here and  
**[7:05:54]** I'm going to copy everything here so  
**[7:05:56]** from name images price category all the  
**[7:05:59]** way to color but without the params that  
**[7:06:01]** store ID because you can see we already  
**[7:06:03]** have that here so I'll just paste it  
**[7:06:05]** right here and there we go we speed up  
**[7:06:07]** that process uh by a lot we can leave  
**[7:06:10]** this store ID authorization to uh be as  
**[7:06:13]** it is and all we have to do is we modify  
**[7:06:15]** this so the product we are updating is  
**[7:06:18]** product of course not billboard uh the  
**[7:06:21]** where is correct but the data is  
**[7:06:23]** different so we are updating the name  
**[7:06:25]** price category ID color ID size ID  
**[7:06:29]** images so whenever we uh update the  
**[7:06:32]** images what we want to do is call  
**[7:06:35]** delete manyu like  
**[7:06:38]** that uh all right uh and let's see uh  
**[7:06:41]** why are we having uh this error right  
**[7:06:43]** here but before we do that let's do is  
**[7:06:45]** featured here uh and let's do the is  
**[7:06:49]** archived like that and now I'm just  
**[7:06:52]** going to go ahead and see what's going  
**[7:06:53]** on with the  
**[7:06:54]** images so the issue was that we have to  
**[7:06:57]** modify this query a little bit so we are  
**[7:06:59]** actually not going to need to have this  
**[7:07:01]** in a constant we're going to do that but  
**[7:07:03]** later first we're just going to do a  
**[7:07:05]** general query to update this specific  
**[7:07:07]** product using update like this so now  
**[7:07:10]** you can see this error went away and  
**[7:07:12]** then we're going to go ahead and uh add  
**[7:07:15]** a constant to this actual product by  
**[7:07:17]** creating new images so now we deleted  
**[7:07:18]** all images and now we're going to create  
**[7:07:20]** new ones so  
**[7:07:21]** const product is equal await Prisma db.  
**[7:07:25]** product. update like that where ID is  
**[7:07:29]** equal to params  
**[7:07:32]** product  
**[7:07:34]** ID like that and let's go ahead and pass  
**[7:07:37]** in the data so the data is going to be  
**[7:07:39]** images and inside we're going to go  
**[7:07:42]** ahead uh and  
**[7:07:45]** create so create like this sorry create  
**[7:07:50]** manyu data which is an array we're going  
**[7:07:53]** to spread the images map we're going to  
**[7:07:55]** get individual image which is a type of  
**[7:07:58]** URL uh which is a type of object which  
**[7:08:00]** has the UR L type of string inside and  
**[7:08:03]** I'm just going to return that image  
**[7:08:05]** there there we go and I think we are  
**[7:08:07]** missing the product ID from my  
**[7:08:09]** parameters here so let me just go ahead  
**[7:08:12]** inside of this patch function here yes  
**[7:08:15]** of course so I forgot in in this patch I  
**[7:08:18]** still have the billboard ID so it's  
**[7:08:19]** going to be product ID inside of here  
**[7:08:22]** and then we also have to change this  
**[7:08:23]** check for billboard ID and say product  
**[7:08:26]** ID is required and then we check this  
**[7:08:29]** with product ID as well  
**[7:08:32]** uh so this is this General update that  
**[7:08:33]** we are doing and inside we use this  
**[7:08:35]** perfect so that is now uh  
**[7:08:38]** resolved and now we can go ahead and  
**[7:08:41]** just pass in that product right here and  
**[7:08:43]** change this to product patch like that  
**[7:08:47]** perfect and one more thing uh we have to  
**[7:08:50]** resolve is the uh Delete function let's  
**[7:08:52]** go all the way down first let's change  
**[7:08:54]** this to product ID like that change this  
**[7:08:58]** to product ID as well product ID is  
**[7:09:02]** required this authorization step can  
**[7:09:04]** stay the same we are not deleting the  
**[7:09:06]** billboard instead the product so await  
**[7:09:08]** Prisma be. product. delete manyu using  
**[7:09:11]** the product ID like that and I think  
**[7:09:15]** that is it so we just pass in the  
**[7:09:17]** product here and we replace the  
**[7:09:19]** billboard with product delete let's go  
**[7:09:22]** ahead and search for billboard inside of  
**[7:09:24]** this route nothing let's check uh here  
**[7:09:27]** nothing I think this should work as  
**[7:09:30]** expected so I'm going to go ahead and  
**[7:09:32]** refresh this page right here I'm already  
**[7:09:35]** going to prepare my network tab here  
**[7:09:38]** let's go ahead and let's upload uh some  
**[7:09:40]** images so I'm just going to expand this  
**[7:09:42]** a little bit there we go so we add this  
**[7:09:44]** two images uh let's see what happens  
**[7:09:47]** with that so okay that is uploaded I'm  
**[7:09:50]** going to add this white shirt so white  
**[7:09:53]** shirt like that the price is going to be  
**[7:09:55]** $99 the category is going to be glasses  
**[7:09:57]** size is going to be medium color is  
**[7:09:59]** going to be black and it's going to be  
**[7:10:00]** featured and and I'm going to click  
**[7:10:02]** create and it seems like it's working  
**[7:10:06]** and it has redirected us back and there  
**[7:10:08]** we go white shirt it is not archived but  
**[7:10:11]** it it is featured the price is $99 the  
**[7:10:14]** categories glasses oh it says the size  
**[7:10:17]** is glasses as well so we made a mistake  
**[7:10:20]** uh here so let's see if that is a  
**[7:10:23]** mistake uh in our individual product uh  
**[7:10:27]** in our form or in our  
**[7:10:31]** sorry in  
**[7:10:32]** uh in our table so I'm just going to go  
**[7:10:35]** ahead and let's debug this together so  
**[7:10:38]** I'm going to go inside the app folder  
**[7:10:40]** inside dashboard or routes inside my  
**[7:10:43]** products and I'm going to uh get this  
**[7:10:45]** product to see the formatted items first  
**[7:10:48]** uh yes so it's a mistake inside of the  
**[7:10:50]** formatted products so you can see for  
**[7:10:52]** the category I say item. category. name  
**[7:10:54]** and for the size I also say item.  
**[7:10:57]** category. name instead it has to be size  
**[7:11:00]** and now size is medium great so our form  
**[7:11:03]** is working as expected perfect uh and  
**[7:11:07]** now let's go ahead and fix the cell  
**[7:11:09]** actions right here so while we are in  
**[7:11:12]** this folder right here go inside the  
**[7:11:14]** sell actions so this is all inside the  
**[7:11:15]** product folder change the billboard  
**[7:11:18]** column to product column like that and  
**[7:11:22]** let's go ahead and resolve this so this  
**[7:11:23]** is going to be product ID is copy to the  
**[7:11:26]** uh clipboard instead of billboards it's  
**[7:11:27]** going to be products it's going to say  
**[7:11:30]** product deleted this is going to yield  
**[7:11:34]** uh something went wrong like that and  
**[7:11:38]** the edit is going to redirect not to/  
**[7:11:41]** Billboards but slash products like that  
**[7:11:44]** and I think that should be it let's go  
**[7:11:48]** ahead and try so I can copy the ID that  
**[7:11:51]** works let's click update here I'm going  
**[7:11:54]** to change this from white shirt to  
**[7:11:56]** random shirt like that I'm going to  
**[7:11:59]** change the price to 39 I'm going to  
**[7:12:01]** change the uh category to shoes and I'm  
**[7:12:03]** going to uncheck featured and I'm going  
**[7:12:05]** to check archived and I will click save  
**[7:12:07]** changes let's see if that is going to  
**[7:12:10]** work it says product updated there we go  
**[7:12:12]** random shirt archived price has been  
**[7:12:14]** changed category there we go perfect so  
**[7:12:17]** what I want to do is go back here and  
**[7:12:18]** just unchecked featured and checked  
**[7:12:20]** sorry unchecked archived and check  
**[7:12:23]** featured so we can safely load this uh  
**[7:12:25]** in our uh store perfect and I think one  
**[7:12:29]** thing is not working and that is the  
**[7:12:31]** search yes I cannot type anything inside  
**[7:12:33]** that's because my search key is from the  
**[7:12:35]** Billboards which is the label so we have  
**[7:12:37]** to go back uh in my client right here  
**[7:12:40]** when I do the data table so inside  
**[7:12:42]** routes inside products components client  
**[7:12:45]** change the search key to name so there  
**[7:12:49]** we go I think that should now work so if  
**[7:12:51]** I go random random shirt it works if I  
**[7:12:54]** type something else it doesn't perfect  
**[7:12:56]** let's just check the routes right here  
**[7:12:58]** so I'm going to check that uh here let's  
**[7:13:01]** see if it works there we go it works and  
**[7:13:03]** let's try and add uh let's try and only  
**[7:13:06]** load those uh items which have this size  
**[7:13:09]** ID so I'm going to copy this size ID and  
**[7:13:12]** I'm going to add a question mark size ID  
**[7:13:14]** equal to that and I should get the exact  
**[7:13:17]** same result perfect that's exactly what  
**[7:13:19]** I want so our filters are working let's  
**[7:13:21]** confirm that our color ID is working as  
**[7:13:24]** well so I'm going to change this to that  
**[7:13:26]** specific now it's not working because I  
**[7:13:28]** forgot to change the size ID it should  
**[7:13:30]** be color ID  
**[7:13:32]** there we go that works as well let's go  
**[7:13:35]** ahead and check the is featured to be  
**[7:13:38]** true like this that is working perfect  
**[7:13:42]** let's check explicit false okay uh yeah  
**[7:13:45]** basically any value that's given is  
**[7:13:47]** going to uh amount like to True uh great  
**[7:13:50]** great that is exactly what I want and  
**[7:13:53]** I'm just going to test and I'm going to  
**[7:13:54]** update this to archived and save changes  
**[7:13:58]** and then I'm going to refresh again to  
**[7:14:00]** see if that is working as well so I'm  
**[7:14:02]** going to load the products again and  
**[7:14:03]** there we go no products loaded now  
**[7:14:05]** because this is archived perfect and if  
**[7:14:08]** I move it back it should be loaded so  
**[7:14:11]** let's get the product is updated there  
**[7:14:13]** we go it's back inside and let's just  
**[7:14:16]** check if the individual one is working  
**[7:14:18]** so I'm going to copy the ID for this  
**[7:14:20]** product just make sure you copy the  
**[7:14:22]** entire one  
**[7:14:24]** slash there we go no array only that  
**[7:14:27]** individual product our images are all  
**[7:14:29]** populated our category is pop so I can  
**[7:14:31]** see what it is same for our size and  
**[7:14:33]** color perfect you finished the products  
**[7:14:36]** great great  
**[7:14:38]** job let's wrap up our entities by  
**[7:14:41]** creating the last one which is the order  
**[7:14:44]** so I'm going to go ahead and I'm going  
**[7:14:45]** to go in Prisma schema. Prisma I'm going  
**[7:14:48]** to go all the way down and we're going  
**[7:14:51]** to go ahead and create our uh order  
**[7:14:54]** model so go ahead and write model order  
**[7:14:56]** like this it's going to have an ID of  
**[7:14:58]** string which is a type of ID and the  
**[7:15:00]** default value is uu ID like that the  
**[7:15:05]** second field is going to be the relation  
**[7:15:07]** with the store so store ID is going to  
**[7:15:09]** be a string and store is going to be a  
**[7:15:11]** store  
**[7:15:13]** relation store to order like that and  
**[7:15:17]** you already know uh how this has to look  
**[7:15:19]** so we're going to have to add the fields  
**[7:15:21]** which takes in the store ID and the  
**[7:15:24]** references which takes in the ID like  
**[7:15:27]** that uh we're going to add the relation  
**[7:15:29]** in the store later for now let's  
**[7:15:31]** continue and let's add order items which  
**[7:15:33]** is going to be a relation with another  
**[7:15:35]** model which we're going to create now uh  
**[7:15:37]** order item like that and it's going to  
**[7:15:39]** be an array and yes there's an error  
**[7:15:41]** because right now it doesn't exist we're  
**[7:15:43]** going to fix that then we have the is  
**[7:15:45]** paid which is a Boolean and default  
**[7:15:47]** value is going to be false we're going  
**[7:15:51]** to have a phone which is a string with a  
**[7:15:55]** default value of empty because uh we are  
**[7:15:58]** only going to fill this after the order  
**[7:16:00]** has been paid same thing with the  
**[7:16:02]** address so address string at default  
**[7:16:06]** empty like that we're going to have  
**[7:16:08]** created at uh which is going to be a  
**[7:16:11]** date time with a default of now and  
**[7:16:15]** updated at which is a date time with at  
**[7:16:19]** updated at uh decorator like that and  
**[7:16:22]** let's add the  
**[7:16:23]** index for the store ID like that now  
**[7:16:27]** let's go all the way back to our store  
**[7:16:31]** and just after products let's add the  
**[7:16:34]** orders like that which is a type of uh  
**[7:16:37]** order model in an array with a  
**[7:16:39]** relation uh store to order like that  
**[7:16:43]** make sure it matches the one right here  
**[7:16:46]** and now we have to create uh our order  
**[7:16:50]** uh item so let's go ahead and do that so  
**[7:16:52]** our order item is going to be an  
**[7:16:55]** intermediary for a many to many  
**[7:16:56]** relationship between uh order item and  
**[7:16:59]** product so go ahead and write model  
**[7:17:02]** order item like that uh you can copy the  
**[7:17:05]** ID and just paste it because it's the  
**[7:17:08]** same so ID is the ID default UI ID uh  
**[7:17:11]** it's going to have the individual order  
**[7:17:13]** ID which is a string and the relation  
**[7:17:16]** order order at relation Fields order ID  
**[7:17:22]** references ID like that and there we go  
**[7:17:25]** you can see that the error now went away  
**[7:17:27]** besides that it's also going to have a  
**[7:17:28]** relation with the product so give a  
**[7:17:30]** product ID which is a string and a  
**[7:17:32]** relation product product at relation  
**[7:17:35]** Fields product ID references ID like  
**[7:17:40]** that and let's add the index for order  
**[7:17:43]** ID and the index for product ID like  
**[7:17:46]** that and what we have to do now is we  
**[7:17:48]** have to add our relation to the product  
**[7:17:50]** model so this error right here goes away  
**[7:17:53]** so go ahead and find uh your product  
**[7:17:56]** here and just after images I'm going to  
**[7:17:58]** add order items order item  
**[7:18:01]** which is an array there we go that is  
**[7:18:03]** our last Model in Prisma so shut down uh  
**[7:18:07]** the application and go ahead and run npx  
**[7:18:10]** Prisma generate like that and then npx  
**[7:18:14]** Prisma DB push so you we've already done  
**[7:18:17]** this a few times and just wait a couple  
**[7:18:19]** of seconds and that should be it go  
**[7:18:22]** ahead and mpm run Dev your application  
**[7:18:25]** again and I'm just going to collapse  
**[7:18:28]** this and refresh what we're going to do  
**[7:18:29]** now is we're going to create uh well the  
**[7:18:33]** option to actually look at our orders  
**[7:18:35]** but our orders are going to be much  
**[7:18:36]** simpler because there will be no form to  
**[7:18:38]** create an order so it's only going to be  
**[7:18:40]** a table and we're not going to have an  
**[7:18:41]** API for it so go ahead in the components  
**[7:18:45]** in the main navigation right here and  
**[7:18:46]** after the products copy this paste it  
**[7:18:50]** and name it orders like that and rename  
**[7:18:53]** these routes to orders like this so  
**[7:18:55]** there we go that's our last route if we  
**[7:18:57]** click of course we get a 404 so let's go  
**[7:18:59]** ahead and fix that  
**[7:19:01]** so great now you can go ahead and do the  
**[7:19:04]** good old thing we do always in the  
**[7:19:06]** dashboard routes go ahead and copy the  
**[7:19:08]** Billboards and paste it inside and  
**[7:19:11]** rename that to orders and once you  
**[7:19:14]** refresh this 404 uh will go away one  
**[7:19:17]** cool thing about that is that we don't  
**[7:19:19]** need the this ID folder so we can  
**[7:19:22]** completely remove that one it's not  
**[7:19:24]** going to have the ad new at all so let's  
**[7:19:26]** go in page. DSX and let's replace the  
**[7:19:29]** Billboards page with the orders page uh  
**[7:19:33]** like that great and then instead of  
**[7:19:35]** calling the Billboards we're going to  
**[7:19:37]** call the orders using Prisma DV so  
**[7:19:39]** orders uh the wear is fine sorry order  
**[7:19:43]** individual uh the wear is fine but we're  
**[7:19:46]** also going to  
**[7:19:48]** include we're going to include order  
**[7:19:50]** items like that and inside we are going  
**[7:19:53]** to include the product like that so we  
**[7:19:57]** can use those array of order items  
**[7:19:59]** because our order can have many items  
**[7:20:02]** inside which have individual products so  
**[7:20:05]** that way uh we can combine the prices of  
**[7:20:07]** all of those great so I'm going to  
**[7:20:09]** extend this now and we're going to  
**[7:20:12]** iterate over orders instead of uh  
**[7:20:15]** Billboards and it's going to be  
**[7:20:17]** formatted orders like that and that's  
**[7:20:20]** what we will pass to the client now  
**[7:20:22]** let's go ahead and let's just resolve  
**[7:20:24]** our uh our orders here so remove the  
**[7:20:28]** label instead give it a phone with item.  
**[7:20:31]** phone like that address with item.  
**[7:20:35]** address uh products is going to be item.  
**[7:20:39]** order items like that map order item  
**[7:20:43]** individual one and we're going to return  
**[7:20:45]** order item. product. name so we just  
**[7:20:48]** created an array now and then we're  
**[7:20:50]** going to join that array and turn it  
**[7:20:52]** into a string and separate each product  
**[7:20:54]** with a comma and a space like that so  
**[7:20:58]** that's going to look really nice in our  
**[7:20:59]** table and for the total price we have to  
**[7:21:02]** do a similar thing so I'm going to  
**[7:21:05]** immediately add my formater here so  
**[7:21:08]** formit with from at/ li/ URS and I'm  
**[7:21:11]** going to move it to the Prisma right  
**[7:21:13]** here form that format like that and  
**[7:21:17]** inside I'm going to run uh the iteration  
**[7:21:19]** so item. order items.  
**[7:21:23]** reduce go ahead and open parentheses and  
**[7:21:26]** write total comma item like that go  
**[7:21:30]** ahead and open a  
**[7:21:32]** function uh and just at uh the after  
**[7:21:35]** this function give it a default value of  
**[7:21:37]** zero like that so that's what we're  
**[7:21:38]** going to start with perfect and we just  
**[7:21:41]** write uh return total plus whoops total  
**[7:21:46]** plus number item. product. price and  
**[7:21:50]** just add a comma like this and there we  
**[7:21:53]** go so this is what we did we wrapped our  
**[7:21:56]** uh array of U well not an array sorry we  
**[7:21:59]** run a reduce function over all of our  
**[7:22:01]** order items and we combined the previous  
**[7:22:04]** item with the next item and we combined  
**[7:22:07]** their total price starting from zero and  
**[7:22:10]** we then turned that into we then  
**[7:22:12]** formatted that number uh great and now  
**[7:22:16]** let's go ahead and let's resolve the  
**[7:22:17]** billboard column so I'm going to go uh  
**[7:22:19]** inside my components right here I'm  
**[7:22:23]** going to go in the columns and I'm going  
**[7:22:24]** to change the billboard column to order  
**[7:22:27]** column like that uh the ID uh can stay  
**[7:22:31]** the same but instead of label we're  
**[7:22:33]** going to have a phone we're also going  
**[7:22:35]** to have address we're going to have is  
**[7:22:37]** paid which is a  
**[7:22:39]** Boolean uh we're going to have let's see  
**[7:22:43]** we're going to have the total  
**[7:22:45]** price which is a string because we  
**[7:22:49]** format it and we're going to have  
**[7:22:51]** products which is also a string because  
**[7:22:54]** we turn the array of products uh into a  
**[7:22:56]** string using do join and now let's just  
**[7:22:59]** modify this so this is going to be uh  
**[7:23:04]** products products like that you can see  
**[7:23:08]** how now this says products here uh we're  
**[7:23:11]** also going to have so I'm just going to  
**[7:23:12]** copy this and paste it besides products  
**[7:23:15]** it's going to be  
**[7:23:16]** phone phone like that besides that we're  
**[7:23:22]** going to have the  
**[7:23:25]** address there we go I'm going to copy  
**[7:23:28]** that again uh alongside address we're  
**[7:23:30]** going to have the total  
**[7:23:33]** price so total price like that uh and  
**[7:23:38]** we're also going to have the the last  
**[7:23:40]** one is going to be actually is paid like  
**[7:23:42]** this and the header is going to be paid  
**[7:23:45]** there we go just like that and we don't  
**[7:23:48]** need the last one so we don't need any  
**[7:23:50]** actions because we won't be able to do  
**[7:23:52]** anything with the orders besides  
**[7:23:54]** actually displaying them because stripe  
**[7:23:56]** is going to create their orders not us  
**[7:23:59]** uh great so just make sure that this  
**[7:24:00]** total price address phone products and  
**[7:24:03]** is paid match everything inside of this  
**[7:24:05]** order column and then meaning match all  
**[7:24:08]** of this here so let's go ahead and  
**[7:24:10]** change this billboard column to order  
**[7:24:12]** column like that uh perfect and let's  
**[7:24:17]** just see uh what's wrong here so I think  
**[7:24:20]** it's because oh yes let's go into the  
**[7:24:22]** order column uh and let's see if  
**[7:24:25]** something is missing so just a  
**[7:24:28]** second yeah we missing the is paid I  
**[7:24:32]** think yeah it's nowhere here so just add  
**[7:24:34]** is paid to be item that is paid there we  
**[7:24:38]** go and now the error uh is gone and now  
**[7:24:41]** let's just go ahead and let's uh change  
**[7:24:43]** the build boo client  
**[7:24:45]** to so I'm going to change all instances  
**[7:24:47]** of billboard client here to uh be order  
**[7:24:51]** client like that change the billboard  
**[7:24:53]** column to order  
**[7:24:56]** column there we go and change this uh  
**[7:25:00]** yeah yeah we have to go back to page.  
**[7:25:01]** TSX and just fix the import so it's  
**[7:25:03]** order client like that right here and in  
**[7:25:06]** the import here perfect and now we can  
**[7:25:09]** go inside of our uh inside of our client  
**[7:25:13]** here change the Billboards title to  
**[7:25:15]** orders and manage orders for your store  
**[7:25:19]** and there's not going to be this button  
**[7:25:21]** meaning you don't need this so yeah I  
**[7:25:24]** just deleted this button if you didn't  
**[7:25:25]** see so this button right here for the  
**[7:25:27]** Billboards no need for that and you can  
**[7:25:29]** also remove this D  
**[7:25:30]** because there's nothing that needs to  
**[7:25:32]** encapsulate this heading uh great and  
**[7:25:36]** let's see if there's something else we  
**[7:25:37]** have to remove this yeah so basically we  
**[7:25:40]** don't need this at all so no need for  
**[7:25:42]** this heading no need for this separator  
**[7:25:44]** and no this for the API list at all  
**[7:25:46]** meaning no need for router and no need  
**[7:25:48]** for params we just need the data and we  
**[7:25:50]** just need this data table and we're  
**[7:25:52]** going to search by  
**[7:25:54]** products like that meaning no need for  
**[7:25:56]** this button no need for API list for  
**[7:25:58]** Plus or this so a very simple uh  
**[7:26:02]** components  
**[7:26:03]** perfect okay and we can also remove the  
**[7:26:06]** cell action because we're not using that  
**[7:26:08]** anywhere as well there we go so that is  
**[7:26:11]** finished that has finished the front end  
**[7:26:13]** for our  
**[7:26:14]** orders what's left to do in the  
**[7:26:16]** dashboard page is the actual dashboard  
**[7:26:19]** so this overview tab right here and the  
**[7:26:22]** API calls for the web Hooks and the  
**[7:26:25]** stripe but before we do that in my sense  
**[7:26:28]** it doesn't have it doesn't make any  
**[7:26:31]** sense to uh do that because we have no  
**[7:26:33]** orders and we cannot manually create  
**[7:26:35]** orders it can only be done through  
**[7:26:37]** stripe which needs to be connected to  
**[7:26:39]** the front end store so what we're going  
**[7:26:40]** to do is we're going to start creating  
**[7:26:42]** the frontend store right here I have the  
**[7:26:45]** new environment and we're going to go  
**[7:26:47]** ahead and go into our terminal so just  
**[7:26:49]** prepare that have a new terminal open  
**[7:26:52]** new vs code and open a new tab and we're  
**[7:26:54]** going to go ahead and run the command to  
**[7:26:56]** start a new next 13 project so run npx  
**[7:27:01]** create-- apppp at latest and let's name  
**[7:27:05]** this uh e-commerce Das store D-  
**[7:27:10]** typescript D- tailwind and D- Sint like  
**[7:27:14]** this so I'm going to expand so you can  
**[7:27:15]** see the entire command so npx create--  
**[7:27:19]** apppp at latest give the name of your uh  
**[7:27:22]** project so the last one was called  
**[7:27:23]** e-commerce admin this is going to be  
**[7:27:25]** e-commerce store D- typescript D-  
**[7:27:27]** tailwind and D- Sint and go ahead and  
**[7:27:31]** press enter and let's see the questions  
**[7:27:33]** which we have to answer so no for Source  
**[7:27:36]** yes for app router uh no for  
**[7:27:38]** customization and just wait for this to  
**[7:27:41]** install great so this is installed now  
**[7:27:43]** and one thing I just want to mention  
**[7:27:45]** make sure you are running your admin so  
**[7:27:48]** your admin needs to be running at the  
**[7:27:49]** same time and your admin is going to be  
**[7:27:51]** running on the port 3000 so you can see  
**[7:27:54]** I'm refreshing here and it's right here  
**[7:27:56]** on Port 3000 and this one is going to be  
**[7:27:58]** running on another port but before we go  
**[7:28:01]** there let's go ahead and open this newly  
**[7:28:03]** created uh app so I'm going to click  
**[7:28:05]** open here and I'm going to find uh my so  
**[7:28:07]** this was the e-commerce admin and this  
**[7:28:09]** is the e-commerce store this is the new  
**[7:28:10]** application right here there we go and  
**[7:28:13]** before I start the project I'm just  
**[7:28:15]** going to go inside the app folder inside  
**[7:28:17]** global. CSS and I'm going to remove  
**[7:28:19]** absolutely everything from here and I'm  
**[7:28:22]** just going to add HTML comma  
**[7:28:25]** body root and give it a height of 100 %  
**[7:28:30]** so that's it for my Global CSS I'm not  
**[7:28:33]** going to explain what's here because  
**[7:28:34]** this is the second time we are opening  
**[7:28:36]** the next1 13 app uh I'm going to remove  
**[7:28:39]** the page. TSX from here so we're not  
**[7:28:41]** going to use it here instead inside the  
**[7:28:44]** app folder I'm going to create a new  
**[7:28:45]** organizational folder called uh routes  
**[7:28:49]** like that and inside I'm going to create  
**[7:28:51]** a page. DSX file like that and that file  
**[7:28:54]** is going to be called homepage like this  
**[7:28:58]** and all I'm going to say is hello store  
**[7:29:00]** like that so very simple structure  
**[7:29:02]** inside my app folder I have the  
**[7:29:03]** organizational routes folder which  
**[7:29:05]** doesn't affect the URL so this is still  
**[7:29:07]** the index page and in the globals that  
**[7:29:09]** CSS uh I've kind of removed uh all of  
**[7:29:12]** the stuff except this HTML and I left  
**[7:29:14]** the Tailwind directives uh this warning  
**[7:29:17]** is fine that's because it's it's it's  
**[7:29:20]** unknown to CSS but you can fix this with  
**[7:29:22]** an extension uh or some other way anyway  
**[7:29:25]** it doesn't affect our development great  
**[7:29:27]** now let's go in our layout. vsx right  
**[7:29:30]** here and what I want to do here is I  
**[7:29:32]** want to add a specific font so we're not  
**[7:29:34]** going to use enter instead we're going  
**[7:29:36]** to use urbanist so go ahead and use that  
**[7:29:38]** and replace this with urbanist and uh  
**[7:29:41]** you don't have to name this inter now  
**[7:29:43]** because it doesn't make sense let's name  
**[7:29:45]** this font and just pass font. class name  
**[7:29:47]** here uh perfect and change this title to  
**[7:29:51]** store and change this to be uh I don't  
**[7:29:55]** know store again perfect and now that we  
**[7:29:59]** have that you can go ahead and try and  
**[7:30:01]** run the application so uh let's I just  
**[7:30:04]** have to update my terminal so let me  
**[7:30:06]** just do that so just go ahead and run  
**[7:30:08]** mpm run Dev and make sure that you have  
**[7:30:11]** the other app running so you get the  
**[7:30:13]** same warning that I have and that is  
**[7:30:15]** that Port 3000 is in use using 3001  
**[7:30:19]** instead so now you have two applications  
**[7:30:22]** running one is the uh store right here  
**[7:30:25]** you can see with the urbanist font and  
**[7:30:27]** our text hello store which comes from  
**[7:30:29]** the only route we have page. thex right  
**[7:30:32]** here uh and this and here I have as you  
**[7:30:35]** can see the I'm just going to zoom out  
**[7:30:37]** here so here I have the uh dashboard on  
**[7:30:40]** 3000 and here I have uh the store  
**[7:30:44]** perfect so now that we have that let's  
**[7:30:46]** go ahead and let's start developing here  
**[7:30:48]** so I'm going to go uh inside of my  
**[7:30:50]** layout. DSX here and what I'm going to  
**[7:30:53]** do is I'm going to collapse this  
**[7:30:55]** children inside the  
**[7:30:57]** body and at the bottom I'm going to add  
**[7:30:59]** add a very simple footer component and  
**[7:31:02]** of course we're going to get an error  
**[7:31:03]** when we save because that does not exist  
**[7:31:06]** so let's go ahead outside of the app  
**[7:31:07]** folder and create a new folder called  
**[7:31:10]** components like that uh and now inside  
**[7:31:13]** of there we're going to create a new  
**[7:31:14]** file called footer. DSX let's go ahead  
**[7:31:18]** and write footer like this and all I'm  
**[7:31:21]** going to do is write footer like that  
**[7:31:24]** and we can save for now and we can go  
**[7:31:26]** back in our layout and import that uh  
**[7:31:29]** from components so go ahead and write  
**[7:31:34]** import putter from add components Booter  
**[7:31:37]** like that and I'm just going to reorder  
**[7:31:39]** my imports the way I like it there we go  
**[7:31:42]** so nothing has changed yet but the error  
**[7:31:44]** has gone away so we can go back in the  
**[7:31:45]** footer now and let's give this a class  
**[7:31:48]** name of vg- white and Border DT like  
**[7:31:52]** that so there we go this whole place is  
**[7:31:54]** now going to be a footer because we  
**[7:31:56]** don't have any content at the top and  
**[7:31:58]** let's go ahead and create a d here with  
**[7:32:01]** a class name of mx- AO py d10 like that  
**[7:32:07]** and inside I'm going to create a  
**[7:32:09]** paragraph with the class name text-  
**[7:32:12]** Center text- extra small and text- black  
**[7:32:16]** like that and I'm going to write add  
**[7:32:19]** sign copy so this is going to create the  
**[7:32:22]** copyright sign uh I don't know  
**[7:32:25]** 2023 uh fake store name like that  
**[7:32:28]** incorporated All Rights  
**[7:32:34]** Reserved like that uh something like  
**[7:32:38]** this so fake store name a Incorporated  
**[7:32:41]** All Rights Reserved there we go and now  
**[7:32:43]** that you have that uh we finished our  
**[7:32:46]** footer so we can go ahead and start  
**[7:32:48]** creating uh our navigation bar so I'm  
**[7:32:50]** going to go back in my layout and the  
**[7:32:52]** same way I did with my children here I'm  
**[7:32:54]** going to add a enough bar right  
**[7:32:56]** here uh and once I save of course I'm  
**[7:32:59]** going to get an error because navbar  
**[7:33:01]** does not exist so let's go in our  
**[7:33:03]** components and create a new file called  
**[7:33:05]** navb bar. DSX like that and inside of  
**[7:33:09]** there go ahead and quickly create the  
**[7:33:11]** Novar component uh with a div and give  
**[7:33:15]** it a class name of Border DB and just  
**[7:33:18]** say navbar like that and then you can go  
**[7:33:21]** back in layout right  
**[7:33:23]** here and we can go ahead and import that  
**[7:33:26]** as well so  
**[7:33:27]** import from at SL components  
**[7:33:31]** slash navbar like that there we go uh so  
**[7:33:36]** now we have Navar we have the children  
**[7:33:38]** and we have the fter right here so let's  
**[7:33:41]** further develop our nav bar uh before we  
**[7:33:44]** can continue we actually have to create  
**[7:33:46]** uh another component which is going to  
**[7:33:48]** be called our container so let's go  
**[7:33:50]** ahead and let's go inside the components  
**[7:33:52]** and create a new folder called UI and  
**[7:33:55]** inside I'm going to create a new file  
**[7:33:56]** called container. DSX go ahead head and  
**[7:34:00]** name it container like that create a div  
**[7:34:04]** with a class name of mx- aouto and Max  
**[7:34:08]** DW D7 XL so if we uh have an extremely  
**[7:34:13]** large screen uh there is a limit to how  
**[7:34:16]** much our container is going to extend  
**[7:34:19]** let's go ahead and create an interface  
**[7:34:20]** for container so container props like  
**[7:34:23]** that it's going to have children which  
**[7:34:24]** is react. react  
**[7:34:27]** node like that and we're going to pass  
**[7:34:29]** those props here so react. FC uh uh  
**[7:34:33]** container  
**[7:34:36]** props and we're going to extract the  
**[7:34:38]** children so let's go ahead and let's  
**[7:34:40]** write children like that perfect and now  
**[7:34:44]** that we have that we can go back in our  
**[7:34:46]** Navar component and we can continue  
**[7:34:48]** developing so just below add the  
**[7:34:52]** container from Dash UI container like  
**[7:34:56]** that and you already know I'm going to  
**[7:34:58]** replace that with SL component on uh UI  
**[7:35:00]** container like that there we go perfect  
**[7:35:05]** now what I'm going to do is I'm going to  
**[7:35:06]** create a link here so link from next  
**[7:35:10]** Dash link like that uh inside I'm going  
**[7:35:13]** to add a paragraph which is going to say  
**[7:35:15]** store like that and we have an error  
**[7:35:18]** because we have not passed anything into  
**[7:35:19]** the link so let's get it an hre of Slash  
**[7:35:22]** like that so that fixes it uh and let's  
**[7:35:25]** give it a class name of margin left D4  
**[7:35:28]** Flex l l g ml- z and GAP  
**[7:35:33]** dx-2 like that and now let's just go  
**[7:35:36]** ahead uh and give this a class  
**[7:35:39]** name of font Das bold and text whoops  
**[7:35:42]** font Das bold and text- XL like that  
**[7:35:46]** there we go so now we have a nice uh  
**[7:35:48]** store here and it's a link to the root  
**[7:35:49]** of the page perfect and just uh I want  
**[7:35:52]** to wrap this link inside the div so I'm  
**[7:35:54]** going to go ahead and write that I'm  
**[7:35:56]** going to write a div here like this  
**[7:36:00]** and I'm going to give this a class name  
**[7:36:02]** of relative PX D4 SM  
**[7:36:06]** smx-6 LG px-8 so different padding  
**[7:36:10]** depending on the screen size uh Flex  
**[7:36:12]** height is going to be fixed 16 and items  
**[7:36:15]** are going to be centered so there we go  
**[7:36:17]** you can see how now our navigation bar  
**[7:36:19]** looks much bigger uh great so now that  
**[7:36:22]** we have that I'm just going to expand a  
**[7:36:23]** little bit so you can see the entire  
**[7:36:25]** thing uh let's go ahead let's continue  
**[7:36:28]** developing and outside side of our link  
**[7:36:31]** let's go ahead and let's add the main  
**[7:36:33]** nav component and this main nav  
**[7:36:36]** component uh is going to render our  
**[7:36:38]** routes so let's go ahead and yes of  
**[7:36:42]** course we get the error now so not  
**[7:36:44]** inside UI but inside components create a  
**[7:36:45]** new file main dn. DSX like this uh let's  
**[7:36:50]** go ahead and write main nav like this uh  
**[7:36:53]** just don't misspell it so main nav there  
**[7:36:56]** we  
**[7:36:57]** go and inside I'm just going to return  
**[7:37:01]** uh let's return a nav like this and I'm  
**[7:37:03]** just going to say main nav text perfect  
**[7:37:06]** so we can go back into the N bar and fix  
**[7:37:08]** that import now so I'm going to go here  
**[7:37:12]** and write import main nav from s/  
**[7:37:15]** components SL main dnv like that perfect  
**[7:37:20]** now that we have that we can go ahead  
**[7:37:22]** inside the M main KN component uh and  
**[7:37:25]** let's go ahead and let's add some props  
**[7:37:27]** to this so I'm going to go ahead and  
**[7:37:29]** write interface uh main nav props like  
**[7:37:34]** that it's going to take some data and  
**[7:37:36]** this data uh for now let's go ahead and  
**[7:37:39]** give it an any we're going to fix that  
**[7:37:40]** in a second uh and let's go ahead and  
**[7:37:42]** write react. FC to be main nav props  
**[7:37:46]** like that and just extract the data  
**[7:37:49]** inside uh perfect so now we're going to  
**[7:37:52]** use this data which is going to be an  
**[7:37:54]** array of our routes so go ahead and get  
**[7:37:56]** the path name first cons path name is  
**[7:37:59]** equal to use path name and you can  
**[7:38:02]** import that uh from next navigation so  
**[7:38:05]** mark this entire component as client and  
**[7:38:07]** write import use path name  
**[7:38:11]** whoops use path name from next SL  
**[7:38:17]** navigation like that and execute this  
**[7:38:19]** hook right here perfect and now we're  
**[7:38:21]** going to use const routes to be data.  
**[7:38:24]** map we're going to have the individual  
**[7:38:26]** route like  
**[7:38:28]** that and and the H ra is going to be  
**[7:38:30]** backx slash  
**[7:38:33]** category slash special object route. ID  
**[7:38:38]** like that perfect and label is going to  
**[7:38:40]** be route. name like that and active is  
**[7:38:43]** going to be path name is identical to  
**[7:38:46]** backck SL category SL  
**[7:38:50]** route. ID like that and yes this is an  
**[7:38:52]** error but it's going to go away once we  
**[7:38:53]** Define the props uh instead of any here  
**[7:38:56]** uh there we go now let's go ahead and  
**[7:38:59]** let's go inside of this uh knob right  
**[7:39:01]** here and let's give this a class  
**[7:39:04]** name of  
**[7:39:06]** MX-6 Flex items D Center space- x-4 and  
**[7:39:11]** LG space-  
**[7:39:13]** X-6 like that uh all right uh and I just  
**[7:39:17]** want to to fix this error uh you can go  
**[7:39:19]** into the nav bar and give this a data of  
**[7:39:22]** an empty array like this there we go uh  
**[7:39:25]** so now we don't have that error and we  
**[7:39:27]** can continue developing so instead of  
**[7:39:28]** this text right here we're going to go  
**[7:39:30]** and iterate over the routes so routes.  
**[7:39:32]** map take the individual route and  
**[7:39:34]** immediately return a link from next link  
**[7:39:38]** inside we're going to render route.  
**[7:39:40]** label like that and give this a key of  
**[7:39:45]** route. hre and a hre of route. hre as  
**[7:39:51]** well and a class name so for class name  
**[7:39:55]** we're going to need to use uh uh our  
**[7:39:57]** util to merge the classes and we can  
**[7:39:59]** actually copy that from our previous  
**[7:40:01]** project so I'm going to go in my  
**[7:40:03]** previous project right here in my Libs  
**[7:40:05]** in my udil right here and I will copy  
**[7:40:08]** these two things great so we're going to  
**[7:40:10]** create the same structure so lib and  
**[7:40:12]** udil so go ahead here and go ahead uh to  
**[7:40:16]** the root of your folder and create a new  
**[7:40:18]** folder called lib and inside create  
**[7:40:22]** .ds and paste this inside so obviously  
**[7:40:25]** we need to install this two let's go  
**[7:40:27]** into our terminal right here I will shut  
**[7:40:28]** down the app and write mpm uh install  
**[7:40:32]** clsx and Tailwind Das merge so make sure  
**[7:40:36]** you install clsx and Tailwind Das merge  
**[7:40:39]** and just press  
**[7:40:42]** enter okay and npm run Dev again and you  
**[7:40:46]** can refresh just to confirm that it's  
**[7:40:48]** working and now we can go back here and  
**[7:40:51]** we can import that CN from at/ Libs slil  
**[7:40:56]** like this  
**[7:40:58]** perfect there here we go and now inside  
**[7:41:01]** of here uh what we can do is open the  
**[7:41:04]** first route so text- smm font D medium  
**[7:41:09]** uh transition Das colors hover text-  
**[7:41:12]** black like that if route is active in  
**[7:41:16]** that case it's going to be tax- black  
**[7:41:18]** otherwise tax- neutral D 500 like that  
**[7:41:24]** perfect so now let's go ahead uh and uh  
**[7:41:27]** let's create the actual type for for  
**[7:41:29]** this data so go and open your sidebar  
**[7:41:33]** I'm going to close everything and at the  
**[7:41:34]** root of my file I'm going to create a  
**[7:41:36]** new uh file called types. DS and first  
**[7:41:40]** I'm going to define the billboard so  
**[7:41:42]** export interface billboard like that  
**[7:41:45]** it's going to have an ID of string and  
**[7:41:47]** it's going to have a name of string uh  
**[7:41:50]** and it's going to have image URL of  
**[7:41:51]** string as well and then we can export  
**[7:41:54]** our interface for category which is  
**[7:41:56]** going to have an ID of string and name  
**[7:41:59]** of string and a billboard of billboard  
**[7:42:03]** like that there we go and now we can go  
**[7:42:06]** back uh inside of our components inside  
**[7:42:09]** our main nav and change this to category  
**[7:42:12]** like this from types and make sure it's  
**[7:42:14]** an array like this and there we go now  
**[7:42:16]** all of our types have gone away perfect  
**[7:42:19]** and what we can actually go ahead and  
**[7:42:21]** attempt now is to load our categories uh  
**[7:42:24]** so one thing I want to mention is that I  
**[7:42:26]** have no affiliation with this fake store  
**[7:42:28]** name so this is just for educational  
**[7:42:31]** purposes right here uh great now let's  
**[7:42:33]** go ahead and let's go uh and try and  
**[7:42:36]** fetch this route so I'm going to go in  
**[7:42:38]** my nav bar right here and this is where  
**[7:42:40]** we are going to uh fetch this so in  
**[7:42:42]** order to do that uh we have to do one  
**[7:42:45]** thing first and that is we have to  
**[7:42:46]** create uh our environment file uh and  
**[7:42:49]** inside of that environment file we have  
**[7:42:51]** to create uh a specific route so let's  
**[7:42:54]** go ahead and do that I'm going to go  
**[7:42:56]** here and I'm going to create a new file  
**[7:42:58]** do environment  
**[7:42:59]** and before I do anything inside please  
**[7:43:02]** go to GE ignore and add that here so do  
**[7:43:05]** environment like this so it's not  
**[7:43:07]** accidentally committed to your project  
**[7:43:09]** okay and now inside which route will I  
**[7:43:11]** put here well we have to go to our store  
**[7:43:14]** click on settings right here and just  
**[7:43:17]** copy this so next public API URL paste  
**[7:43:20]** it here and value is going to be this so  
**[7:43:23]** just copy that and paste it there we go  
**[7:43:26]** that's how easy that was and now we can  
**[7:43:28]** go back in our navbar and we're going to  
**[7:43:30]** go ahead and create an action which is  
**[7:43:33]** going to call our categories so in order  
**[7:43:37]** to do that let's go ahead and let's  
**[7:43:39]** create a new folder called actions like  
**[7:43:43]** that and inside I'm going to go ahead  
**[7:43:45]** and create uh a new file called get-  
**[7:43:50]** categories. DSX and first I'm going to  
**[7:43:53]** import the category from my types like  
**[7:43:57]** that and I'm going to write const URL is  
**[7:44:00]** equal to  
**[7:44:04]** backx process. environment do so this  
**[7:44:07]** new environment variable which we just  
**[7:44:09]** added so next public API URL and just  
**[7:44:12]** paste it here slash categories like that  
**[7:44:16]** and then I'm going to write const get  
**[7:44:19]** categories to be an asynchronous  
**[7:44:21]** function which is going to return a  
**[7:44:23]** promise and inside of that promise a  
**[7:44:27]** category so let's go ahead ahead and  
**[7:44:29]** write const  
**[7:44:31]** response is equal to await patch URL  
**[7:44:35]** like that and return response. Json like  
**[7:44:39]** that and Export default get  
**[7:44:43]** categories like that there we go let's  
**[7:44:45]** go in our nav bar here and what we have  
**[7:44:48]** to do is we have to mark this as a  
**[7:44:50]** synchronous and I'm going to write const  
**[7:44:54]** categories to be await get categories  
**[7:44:58]** from actions get  
**[7:44:59]** categories like that and we're going to  
**[7:45:02]** use these categories to pass that data  
**[7:45:05]** right here and there we go you can see I  
**[7:45:07]** have my glasses and my shoes that's  
**[7:45:09]** because we are fetching the categories  
**[7:45:11]** from this store do you see how amazing  
**[7:45:13]** that is so let's go ahead and let's  
**[7:45:15]** rename these glasses to I don't know  
**[7:45:17]** something else uh dresses something like  
**[7:45:21]** that and save the changes and you're  
**[7:45:23]** going to see what happens once I refresh  
**[7:45:25]** here uh there we go dresses so you have  
**[7:45:27]** to hard refresh I click command shift r  
**[7:45:30]** or you can just put uh export con  
**[7:45:34]** revalidate zero so it's never cached  
**[7:45:37]** there we go now it says dresses and if I  
**[7:45:39]** remove shoes for example delete this  
**[7:45:42]** entirely oh I have a product using this  
**[7:45:45]** category so this is our safety mechanism  
**[7:45:47]** let's see maybe this one uh can be  
**[7:45:49]** deleted yes this one can and if I  
**[7:45:52]** refresh here uh again there we go so  
**[7:45:54]** just shoose you can see how cool uh this  
**[7:45:58]** is great so now that we have the main  
**[7:46:00]** nav finished we're going to go ahead and  
**[7:46:02]** create the Navar actions so go ahead and  
**[7:46:05]** write  
**[7:46:07]** Navar actions like that and save the  
**[7:46:10]** file and of course we get the error  
**[7:46:11]** because it does not uh exist so I'm  
**[7:46:14]** going to go inside components and create  
**[7:46:16]** a new file navbar D actions. DSX like  
**[7:46:20]** that and inside uh let's go ahead and  
**[7:46:23]** Mark this as use client like that and  
**[7:46:26]** let's write uh the knv bar action  
**[7:46:29]** and I'm just going to return a div which  
**[7:46:31]** is going to say hello actions like that  
**[7:46:34]** so we can go back inside Novar and  
**[7:46:37]** import that uh the same way we did with  
**[7:46:39]** main so Navar actions from navbar that  
**[7:46:43]** actions like that there we go so now it  
**[7:46:45]** says hello actions so let's go inside  
**[7:46:48]** and let's add uh some Styles here so I'm  
**[7:46:50]** going to write class name to be ml-  
**[7:46:54]** aouto Flex items D Center and Gap dx-4  
**[7:46:58]** like this so now it's all the way to  
**[7:47:00]** this side exactly uh what we want  
**[7:47:03]** perfect and now we have to create our  
**[7:47:04]** button component so let's go ahead and  
**[7:47:07]** let's do that uh I'm going to go inside  
**[7:47:09]** my UI and create a new file button. TSX  
**[7:47:13]** like that and the way we're going to do  
**[7:47:16]** that is we're going to write uh  
**[7:47:19]** const button is going to be forward ref  
**[7:47:23]** which you can import from react and  
**[7:47:26]** inside we're going to add uh the  
**[7:47:27]** interface so let let's create that  
**[7:47:29]** export interface button props uh it's  
**[7:47:33]** going to extend so extends  
**[7:47:36]** react.  
**[7:47:38]** uh button HTML attributes and inside  
**[7:47:42]** passing the HTML button element like  
**[7:47:44]** that and just give it an empty uh object  
**[7:47:47]** right here so now we can add the HTML  
**[7:47:49]** button element with the props button  
**[7:47:52]** props like that go ahead and open this  
**[7:47:55]** function uh sorry it's a ref so open  
**[7:47:58]** parenthesis and open parenthesis again  
**[7:48:00]** and then you can open uh the object so  
**[7:48:04]** add the class  
**[7:48:05]** name children disabled and type the  
**[7:48:09]** default button and the rest of the props  
**[7:48:13]** great and after this object just add a  
**[7:48:15]** ref like that and then go ahead and  
**[7:48:17]** return this so just write return uh and  
**[7:48:21]** I'm just going to return a button so  
**[7:48:23]** native element and to fix this big red  
**[7:48:25]** error what we have to do is add it a  
**[7:48:27]** display name so Buton but. display name  
**[7:48:30]** is button like this so we are creating  
**[7:48:33]** our own components in this one uh  
**[7:48:35]** because I need uh I needed more freedom  
**[7:48:37]** from the shat CN style for now in the  
**[7:48:39]** future if I know shat CN better I'm  
**[7:48:41]** probably going to add it in all of my uh  
**[7:48:44]** projects but for now it was just for the  
**[7:48:46]** dashboard uh but for the store I needed  
**[7:48:48]** to look a little bit different uh great  
**[7:48:51]** so let's go ahead and let's play around  
**[7:48:52]** with the styles of this button so inside  
**[7:48:54]** I'm going to render the children that's  
**[7:48:56]** the first thing and let's not forget to  
**[7:48:59]** immediately add uh the ref right  
**[7:49:03]** here great uh and now let's go inside  
**[7:49:07]** our Navar actions and I'm going to add  
**[7:49:09]** that button so we can actually uh see  
**[7:49:12]** what we're doing so I'm going to add a  
**[7:49:13]** button here like that uh and let's just  
**[7:49:17]** see I think I forgot to export uh the  
**[7:49:19]** button yeah I must certainly did so  
**[7:49:22]** export default button there we go and  
**[7:49:25]** now we can go back here and let's go  
**[7:49:27]** ahead and import the button from s/  
**[7:49:30]** component slui button like that and one  
**[7:49:34]** thing I don't like is that it's  
**[7:49:35]** capitalized right here so I want to  
**[7:49:37]** change that I want to make it lowercase  
**[7:49:40]** because all of my uh all of my imports  
**[7:49:43]** are lowercase there we go uh okay so now  
**[7:49:46]** I have this error right here because I  
**[7:49:49]** did a renaming so what I'm going to do  
**[7:49:51]** first I'm going to try and reload the  
**[7:49:53]** entire window let's see if that resolves  
**[7:49:55]** it uh I think it does let's see the  
**[7:49:58]** terminal if everything is fine it is  
**[7:50:01]** okay good that resolved it so I just had  
**[7:50:03]** to refresh my uh UI perfect so now that  
**[7:50:06]** we have that inside of this nobar  
**[7:50:09]** actions button uh what I'm going to  
**[7:50:11]** actually do is I'm going to add an icon  
**[7:50:13]** and a text so the first thing we have to  
**[7:50:16]** do is install Lucid react so let's go  
**[7:50:19]** here I'm going to shut down the app and  
**[7:50:20]** write mpm install Lucid D react like  
**[7:50:24]** this and mpm run Dev okay and now that  
**[7:50:28]** that I install that I'm just going to  
**[7:50:29]** refresh my window again and I'm going to  
**[7:50:32]** refresh this here and I'm going to add  
**[7:50:34]** the shopping bag from Lucid react right  
**[7:50:39]** here so it's an icon it's a self closing  
**[7:50:42]** tag let's go ahead and give this a size  
**[7:50:44]** of 20 and a color of white like that so  
**[7:50:49]** nothing we can see yet uh and let's also  
**[7:50:52]** go ahead and give this button a class  
**[7:50:55]** name of flex items dent ENT rounded D4  
**[7:51:01]** BG Das black uh and P x-4 py -2 like  
**[7:51:06]** that okay and now let's go finally back  
**[7:51:09]** in our button component here and let's  
**[7:51:11]** apply those things so let's go ahead to  
**[7:51:15]** the class name prop it's going to be CN  
**[7:51:18]** from lib UIL so I'm just going to  
**[7:51:20]** reorder those like that okay and I'm  
**[7:51:24]** going to  
**[7:51:25]** open CN like this and I'm going to open  
**[7:51:29]** back Tex just so I can write in multiple  
**[7:51:31]** lines so you don't have to use back if  
**[7:51:33]** you don't want to uh it's going to be W  
**[7:51:36]** AO is going to be rounded  
**[7:51:39]** full like that BG is going to be black  
**[7:51:43]** border is going to be  
**[7:51:45]** transparent like that uh PX is going to  
**[7:51:48]** be five py is going to be three so you  
**[7:51:51]** can see how we slowly this is starting  
**[7:51:53]** to look like something uh okay disabled  
**[7:51:57]** is going to be uh uh cursor Das not-  
**[7:52:02]** allowed uh disabled opacity  
**[7:52:06]** D50 text- white font  
**[7:52:11]** semibold cover opacity  
**[7:52:15]** d75 and transition like that and I'm  
**[7:52:19]** also going to pass in uh the class name  
**[7:52:23]** like this there we go so what this does  
**[7:52:26]** is it enables me to overwrite any of  
**[7:52:29]** these classes here the way I did in nvar  
**[7:52:31]** actions you can see that I added some of  
**[7:52:33]** the custom classes so I changed the  
**[7:52:34]** padding I changed the roundedness and  
**[7:52:37]** stuff like that great so we can go back  
**[7:52:40]** uh inside of our navbar actions now and  
**[7:52:43]** what I'm going to write besides the  
**[7:52:45]** shopping bag is going to be a span and  
**[7:52:48]** this span is going to be for now zero  
**[7:52:51]** but it's going to render the amount of  
**[7:52:52]** items I have in my cart so give it an mL  
**[7:52:55]** of two text- smm f- medium and  
**[7:53:00]** text- white like that  
**[7:53:04]** perfect uh okay and now that that is  
**[7:53:07]** finished uh let's go ahead and let's  
**[7:53:09]** just quickly add the mount fix for this  
**[7:53:12]** sbar actions because our cart we're  
**[7:53:14]** going to use our cart here and our cart  
**[7:53:16]** is going to use local storage to  
**[7:53:19]** preserve the amount of items someone has  
**[7:53:21]** in a cart so that can cause problems  
**[7:53:23]** with hydration so I'm going to do a  
**[7:53:24]** little prevention for future uses so  
**[7:53:27]** const is mounted set is mounted from use  
**[7:53:30]** state from react give it a default value  
**[7:53:33]** of false like that and let's write use  
**[7:53:37]** effect from react like  
**[7:53:41]** this and set is mounted is going to be  
**[7:53:44]** true if it's not mounted in that case  
**[7:53:47]** return null like that uh perfect so that  
**[7:53:52]** is it for now for this part uh that  
**[7:53:55]** finishes our navigation bar and what  
**[7:53:57]** we're going to do now is we're going to  
**[7:53:59]** start working uh on loading the  
**[7:54:02]** individual big billboard and some  
**[7:54:04]** products so let's go inside of our page.  
**[7:54:08]** DSX in the app folder right here okay  
**[7:54:12]** and uh what we're going to do here is  
**[7:54:14]** going to replace this and I'm going to  
**[7:54:15]** write container which we can import from  
**[7:54:18]** as/ components UI container which we  
**[7:54:20]** created let's add a div with a class  
**[7:54:24]** name of space- y-  
**[7:54:28]** 10 and  
**[7:54:30]** pb-10 like this uh and we're now going  
**[7:54:34]** to go ahead and create our billboard  
**[7:54:36]** component so go ahead and write  
**[7:54:38]** billboard like that and let's go ahead  
**[7:54:42]** uh and let's add that so inside of my  
**[7:54:44]** components I'm going to create a new  
**[7:54:46]** file billboard. DSX like this let's go  
**[7:54:51]** inside uh and first things first I need  
**[7:54:53]** the billboard type so import billboard  
**[7:54:57]** from typ types like that and let's  
**[7:55:00]** create the interface billboard props so  
**[7:55:04]** data is going to be  
**[7:55:05]** billboard so I'm just going to rename  
**[7:55:08]** this so billboard as billboard type like  
**[7:55:11]** that and then I can pass in the data for  
**[7:55:12]** billboard type and then I can name my  
**[7:55:15]** component billboard there we go uh great  
**[7:55:19]** so let's go ahead and assign this props  
**[7:55:21]** react. FC billboard props like that data  
**[7:55:28]** like this uh and let's create a div here  
**[7:55:31]** with the class name of  
**[7:55:34]** p-4 uh  
**[7:55:36]** SM whoops  
**[7:55:38]** p-6 LG  
**[7:55:41]** p-8 rounded D  
**[7:55:44]** Excel overflow Das hidden like that and  
**[7:55:49]** inside I'm going to create a div with a  
**[7:55:51]** style to be background image go ahead  
**[7:55:55]** and open backs write URL and inside open  
**[7:55:58]** a special object data question mark.  
**[7:56:01]** image URL like that and besides this  
**[7:56:05]** style we're also going to have a class  
**[7:56:07]** name so give this a class name uh of  
**[7:56:11]** rounded D excl relative aspect d  
**[7:56:17]** square like this MD aspect uh is going  
**[7:56:21]** to be a special aspect 2.4 SL1 so this  
**[7:56:25]** is the custom value I found that looks  
**[7:56:27]** good and overflow Das hidden and BG Das  
**[7:56:31]** cover like that perfect so we have those  
**[7:56:34]** class names now now inside of that div  
**[7:56:37]** you're going to open another div with a  
**[7:56:39]** class name h- full w- full Flex Flex D  
**[7:56:45]** column justify Das center items D Center  
**[7:56:50]** text- Center and GAP  
**[7:56:54]** dy-8 like that and inside what we are  
**[7:56:57]** going to do is we're going to render  
**[7:57:00]** another div with a class name of font  
**[7:57:03]** Das bold text- 3XL SM tx-5 Exel LG text-  
**[7:57:09]** 6 Exel SM Max D width of XL and Max D  
**[7:57:16]** wxs on other devices like that so I'm  
**[7:57:19]** just going to expand this entire thing  
**[7:57:20]** so you can see that nicely okay and  
**[7:57:23]** inside I'm going to render the data do  
**[7:57:26]** label like that  
**[7:57:28]** perfect so now I have that uh okay so  
**[7:57:31]** the property label doesn't exist on the  
**[7:57:34]** type billboard uh let's see what that is  
**[7:57:38]** about uh it should exist uh billboard  
**[7:57:41]** type let's go in our types let's see oh  
**[7:57:43]** sign put name instead sorry label in the  
**[7:57:46]** billboard interface great now go back in  
**[7:57:49]** your  
**[7:57:50]** billboard uh where is it okay and now  
**[7:57:53]** the error is gone there we go so just  
**[7:57:55]** make sure you have all of these classes  
**[7:57:57]** here surrounded Excel relative aspect  
**[7:57:59]** Square special aspect for medium  
**[7:58:01]** overflow BG cover uh here we have some  
**[7:58:04]** special alignment for the text and here  
**[7:58:06]** we have the styles for the text  
**[7:58:08]** depending on the viewport so it looks  
**[7:58:10]** nice on all devices great now let's go  
**[7:58:14]** back to page. DSX and what we have to do  
**[7:58:16]** is we have to add the data right here so  
**[7:58:20]** we're going to do this the same way with  
**[7:58:22]** did with the navigation bar uh first  
**[7:58:24]** let's add the uh revalidation so export  
**[7:58:27]** con revalid date is going to be zero so  
**[7:58:29]** it's not cached accidentally and now  
**[7:58:31]** let's go ahead and create a function to  
**[7:58:32]** fetch the individual billboard that we  
**[7:58:35]** want here so I'm going to go in my  
**[7:58:37]** actions I'm going to copy get categories  
**[7:58:39]** and paste it and I'm going to call this  
**[7:58:41]** get- billboard so the individual uh  
**[7:58:44]** billboard right here and what we're  
**[7:58:47]** going to do inside is we're going to get  
**[7:58:48]** the billboard type like this and I'm  
**[7:58:51]** going to change this to slash  
**[7:58:54]** Billboards and it's going to be called  
**[7:58:56]** get billboard like that it's going to  
**[7:58:59]** take the idid which is a type of string  
**[7:59:02]** it's going to return a promise with a  
**[7:59:03]** type of billboard but not an array it's  
**[7:59:05]** going to be a single billboard and this  
**[7:59:07]** can uh be modified a little bit so we're  
**[7:59:09]** going to open back text here wrap this  
**[7:59:12]** in a special object slash ID like that  
**[7:59:16]** so we're going to go to slash billboard  
**[7:59:18]** slash ID that's where we are going to go  
**[7:59:20]** great so we have that now so we can go  
**[7:59:22]** back inside our page. DSX here and let's  
**[7:59:26]** go ahead uh and let's mark this as a  
**[7:59:29]** synchronous like this so we can get the  
**[7:59:32]** billboard const billboard is going to be  
**[7:59:34]** a wait get billboard and what id do I  
**[7:59:37]** put here well whatever I have in my  
**[7:59:40]** Billboards so let's see what I have here  
**[7:59:42]** uh in my Billboards I have another one  
**[7:59:44]** and test so I'm going to go ahead and  
**[7:59:46]** copy the ID of this one and see what  
**[7:59:47]** happens I'm going to paste that here I'm  
**[7:59:50]** going to refresh and let's see uh if  
**[7:59:52]** that works so billboard is not defined I  
**[7:59:53]** forgot to import that so let's go ahead  
**[7:59:56]** and write import billboard from at  
**[7:59:58]** uh Slash components slash billboard like  
**[8:00:01]** that and let's pass in the data of  
**[8:00:04]** billboard I forgot to do both of those  
**[8:00:06]** there we go it says another one and I  
**[8:00:09]** have my background so if I rename this  
**[8:00:11]** to something else let's say I uh say I  
**[8:00:14]** say I don't know explore the special  
**[8:00:20]** collection and save the changes right  
**[8:00:23]** here and then update this there we go  
**[8:00:25]** now it says explore the special  
**[8:00:27]** collection  
**[8:00:28]** uh perfect so now that we've done with  
**[8:00:30]** this we can go ahead and add some  
**[8:00:32]** featured products to this page so to add  
**[8:00:36]** our products we first have to add the  
**[8:00:38]** types for that so I'm going to close  
**[8:00:40]** everything here and I'm going to go  
**[8:00:41]** inside types. DS here and let's go ahead  
**[8:00:44]** and Export interface product like that  
**[8:00:48]** it's going to have an ID of string a  
**[8:00:50]** category of category like that it's  
**[8:00:54]** going to have a name which is a string  
**[8:00:56]** uh price which is also so a string is  
**[8:00:59]** featured which is Boolean like that size  
**[8:01:03]** which is going to be a type of size  
**[8:01:04]** which we don't have yet so just leave  
**[8:01:06]** the error and same for color like that  
**[8:01:10]** uh and images which is going to be an  
**[8:01:11]** array of uh image which we also don't  
**[8:01:14]** have so let's go ahead and create those  
**[8:01:16]** so export interface image is going to be  
**[8:01:19]** uh have an ID of string and URL of  
**[8:01:23]** string and let's see what else so export  
**[8:01:26]** interface  
**[8:01:28]** uh size it's going to have an ID of  
**[8:01:30]** string name of string and value of  
**[8:01:34]** string like that and that is going to be  
**[8:01:36]** the exact same uh for color like that  
**[8:01:40]** perfect so now that we have that uh  
**[8:01:42]** let's go ahead and let's actually first  
**[8:01:44]** create uh the route which is going to  
**[8:01:46]** fetch our products so I'm going to go  
**[8:01:48]** ahead and I'm going to go in my actions  
**[8:01:51]** and we can copy the categories so just  
**[8:01:53]** copy the categories like this and rename  
**[8:01:55]** it to get Dash products like like  
**[8:01:59]** that and inside let's go ahead and let's  
**[8:02:02]** first import the product from our types  
**[8:02:05]** and we need to install a package called  
**[8:02:07]** query string so I'm going to go in my  
**[8:02:09]** terminal here I will shut down the app  
**[8:02:11]** and write mpm install query-string so  
**[8:02:14]** make sure you run this command npm  
**[8:02:16]** install query-string and press enter and  
**[8:02:20]** then go ahead and npm run Dev again and  
**[8:02:23]** just refresh the logo holes  
**[8:02:25]** 3001 great and now let's import Qs from  
**[8:02:29]** query-string and if you want you can  
**[8:02:31]** separate those Imports perfect so now  
**[8:02:34]** instead of using the SL categories we're  
**[8:02:36]** going to use SL products like that and  
**[8:02:38]** change this to product there we go and  
**[8:02:40]** name the function get products like that  
**[8:02:44]** uh perfect and now let's go ahead and  
**[8:02:46]** generate our URL so const URL is going  
**[8:02:49]** to be qs. stringify URL because we're  
**[8:02:53]** going to have some uh filters here so  
**[8:02:55]** before we do that we have to create an  
**[8:02:57]** interface that's going to accept those  
**[8:02:59]** filters so interface query is going to  
**[8:03:02]** be category ID which is an optional  
**[8:03:06]** string uh color ID which is an optional  
**[8:03:09]** string as well and size ID which is an  
**[8:03:13]** optional string as well and is featured  
**[8:03:15]** which is a bullion like that and then we  
**[8:03:18]** can add the query in here so query is a  
**[8:03:21]** type of query like that perfect now  
**[8:03:24]** write the URL to be the URL like that  
**[8:03:28]** and query is going to be color ID query  
**[8:03:31]** do color ID like that size ID query do  
**[8:03:35]** size ID uh category  
**[8:03:39]** ID query. category ID just make sure  
**[8:03:42]** both of these are the same great and is  
**[8:03:46]** featured it's going to be query do is  
**[8:03:49]** featured like that there we go and the  
**[8:03:52]** rest can stay the same perfect so now  
**[8:03:55]** that we have that uh let's go ahead and  
**[8:03:57]** let's go uh inside of our page. TSX  
**[8:04:01]** again so app routes page. TSX here and  
**[8:04:05]** the same way we fetched our billboard so  
**[8:04:07]** const products is going to be a wait get  
**[8:04:10]** products from actions get products like  
**[8:04:13]** that and it expects a query so I'm going  
**[8:04:15]** to go ahead and give it an is featured  
**[8:04:18]** true so on this page this is the landing  
**[8:04:20]** page this is where we're going to load  
**[8:04:22]** our featured products so let's see if we  
**[8:04:25]** have any so in my database right here uh  
**[8:04:27]** sorry in my admin I do have a random  
**[8:04:30]** shirt so that's what should be rendered  
**[8:04:32]** here perfect so what we can go ahead and  
**[8:04:35]** do now is a div here with a class name  
**[8:04:39]** of flex  
**[8:04:41]** flex-all Gap  
**[8:04:43]** dy-8 PX D4 s  
**[8:04:47]** smx-6 and LG  
**[8:04:50]** px-8 like that and in here I'm going to  
**[8:04:53]** create a new component  
**[8:04:55]** product product list like that with a  
**[8:04:59]** title of featured products like that and  
**[8:05:02]** items are going to be products which we  
**[8:05:05]** just fetched from right here so if we  
**[8:05:07]** save of course we're going to get an  
**[8:05:09]** error so let's go inside of our  
**[8:05:11]** components and create a new file  
**[8:05:14]** product-list do PSX so you can see I'm  
**[8:05:17]** kind of inconsistent with what I put  
**[8:05:19]** inside of my UI for example billboard  
**[8:05:21]** can be inside the UI folder so  
**[8:05:23]** practically it's a matter of what you're  
**[8:05:25]** going to reuse versus what is only going  
**[8:05:27]** to be used once you can pick and choose  
**[8:05:29]** how you want to do that just you know uh  
**[8:05:32]** make sure you import it from the same  
**[8:05:33]** place so you don't get errors uh great  
**[8:05:36]** so product list let's go ahead and  
**[8:05:38]** develop that now so I'm going to write  
**[8:05:39]** the uh the quick uh shorthand product  
**[8:05:43]** list  
**[8:05:44]** inside great let's create the interface  
**[8:05:46]** so interface is going to be product list  
**[8:05:49]** props like that title is going to be  
**[8:05:52]** string and items is going to be product  
**[8:05:55]** from our types and it's going to be an  
**[8:05:57]** array of those great so we can now  
**[8:05:59]** assign those props so react. FC uh  
**[8:06:03]** product list props like that with title  
**[8:06:07]** and items perfect and now inside go  
**[8:06:11]** ahead and open a div with a class name  
**[8:06:13]** of space-  
**[8:06:15]** y-4 uh give it an H3 uh which renders  
**[8:06:19]** the title like that and let's save for  
**[8:06:22]** now and go back inside and import this  
**[8:06:24]** so import product list from s/  
**[8:06:27]** components product-list there we go and  
**[8:06:31]** we should render the featured products  
**[8:06:33]** right here perfect now let's go back  
**[8:06:35]** into the product list and let's give  
**[8:06:36]** this some Styles so class name is going  
**[8:06:39]** to be font dbol text D3 Excel like that  
**[8:06:44]** there we go now it looks much better uh  
**[8:06:46]** and let's go uh ahead and first what I  
**[8:06:49]** want to do is I want to create a no  
**[8:06:52]** results component which we're going to  
**[8:06:54]** reuse every time uh our results are  
**[8:06:57]** empty  
**[8:06:58]** so let's go ahead let's put that inside  
**[8:07:00]** UI because we're going to reuse it so  
**[8:07:02]** no- results.  
**[8:07:04]** DSX no results like that go ahead and  
**[8:07:08]** let's return a div with the class name  
**[8:07:10]** of flex items D  
**[8:07:13]** Center justify D Center h- full w- full  
**[8:07:19]** text- neutral  
**[8:07:21]** d500 great and inside we're going to say  
**[8:07:24]** no results found there we go now go back  
**[8:07:28]** in the product list and what we're going  
**[8:07:30]** to do is we're going to check if the  
**[8:07:32]** length of the items is zero so for that  
**[8:07:35]** uh let's go ahead and let's pretend so  
**[8:07:37]** instead of sending products here send an  
**[8:07:39]** empty array like that and go back in the  
**[8:07:41]** product list and we're going to render  
**[8:07:43]** if items that length is equal to zero in  
**[8:07:46]** that case render the no results like  
**[8:07:50]** that and that's should say no results  
**[8:07:52]** found perfect and I'm just going to  
**[8:07:54]** change this to SL components like that  
**[8:07:56]** there we go uh and now we can go back  
**[8:07:58]** and change this to products and it  
**[8:08:01]** should go away because we actually have  
**[8:08:03]** some products it's right here it's the  
**[8:08:05]** random shirt perfect so in my product  
**[8:08:07]** list right here what I'm going to do  
**[8:08:08]** next is I'm going to create a grid which  
**[8:08:11]** is going to render our products so grid  
**[8:08:13]** grid  
**[8:08:14]** ds-1 on small device is going to be grid  
**[8:08:18]** ds-2 on medium it's going to be grid D  
**[8:08:20]** calls D3 and then large is going to be  
**[8:08:23]** grid ds-4 and I'm going to give a gap of  
**[8:08:27]** four to all of those grids so grid grid  
**[8:08:29]** calls one on on extremely small devices  
**[8:08:32]** on small is going to be two on medium  
**[8:08:34]** three and on large is going to be four  
**[8:08:37]** great now let's go ahead and iterate  
**[8:08:39]** over this item so item. map like this  
**[8:08:42]** and item like that and let's go ahead  
**[8:08:45]** for now uh let's just return a div which  
**[8:08:48]** is going to say item. name like that uh  
**[8:08:52]** and let's see uh what is my mistake here  
**[8:08:55]** I think I'm missing I'm definitely  
**[8:08:57]** missing something I'm just not sure what  
**[8:08:59]** okay yeah and let's give this a key of  
**[8:09:02]** item. ID there we go so it says random  
**[8:09:05]** shirt right here so it's loading this  
**[8:09:07]** product right here so now we have to  
**[8:09:08]** create a card which is actually going to  
**[8:09:11]** uh render this so let's go ahead uh and  
**[8:09:14]** let's do that now so I'm going to go  
**[8:09:16]** inside of my UI and I'm going to create  
**[8:09:18]** a new file product- card. DSX like that  
**[8:09:22]** let's go ahead and write product card  
**[8:09:25]** like that and let's give this a div  
**[8:09:28]** product card for now and let's mark it  
**[8:09:32]** as uh use client so use client like this  
**[8:09:36]** perfect and I'm going to go uh back  
**[8:09:38]** inside of here and instead of rendering  
**[8:09:41]** uh this I'm going to go ahead and render  
**[8:09:43]** the product card so I'm going to say  
**[8:09:44]** product card from at UI product card so  
**[8:09:48]** we can change that components if you  
**[8:09:50]** want to you don't have to great and  
**[8:09:53]** let's go ahead and give this a key of  
**[8:09:54]** item. ID and data is going to be it item  
**[8:09:57]** like that perfect so back in the product  
**[8:10:00]** card and let's create the interface so  
**[8:10:03]** interface product card it's going to  
**[8:10:06]** take data which is a type of product  
**[8:10:08]** from types like that let's assign that  
**[8:10:11]** so react. FC product card like that and  
**[8:10:15]** let's extract uh the data inside so data  
**[8:10:20]** like that uh perfect now let's go ahead  
**[8:10:23]** and let's actually make this look like  
**[8:10:25]** something so the first div is going to  
**[8:10:27]** have a class name of BG D white group  
**[8:10:32]** cursor Das pointer like that it's going  
**[8:10:35]** to be rounded D excl  
**[8:10:39]** border padding D3 and space- y-4 great  
**[8:10:44]** so you can see how it's already starting  
**[8:10:45]** to look like something uh great I'm just  
**[8:10:48]** going to expand a little bit so you can  
**[8:10:50]** so you can see how this is responsive  
**[8:10:51]** right you can see how it changes the  
**[8:10:53]** aspect ratio when we get on mobile uh  
**[8:10:56]** perfect great so now that we are here  
**[8:10:58]** inside I'm going to go ahead and I'm  
**[8:11:01]** going to create uh my images and actions  
**[8:11:05]** so open a div inside and give it a class  
**[8:11:08]** name of aspect d  
**[8:11:11]** square rounded D Exel vg- gr-100 and  
**[8:11:17]** relative like this great you can see how  
**[8:11:20]** now there's a space for my image inside  
**[8:11:23]** and I'm going to go ahead and render the  
**[8:11:24]** image so import the image from next SL  
**[8:11:27]** image I'm going to move it and separate  
**[8:11:28]** it right here it's going to be a self  
**[8:11:31]** closing tag let's give it an ALT of  
**[8:11:33]** image like that and as well as give it a  
**[8:11:36]** source of data question mark images  
**[8:11:39]** question mark DOT first  
**[8:11:43]** one. URL like this and what we get is  
**[8:11:47]** that uh well we are missing the vidth so  
**[8:11:50]** and to fix that just add fill like this  
**[8:11:53]** and now we have the invalid Source prop  
**[8:11:55]** so we have to add the host name which is  
**[8:11:57]** the same thing we had to do here so you  
**[8:11:59]** can copy it from here find your next  
**[8:12:01]** config JS oops sorry and just copy the  
**[8:12:05]** images here so go ahead and go back in  
**[8:12:07]** here next config JS and just paste that  
**[8:12:11]** inside and I recommend that you shut  
**[8:12:13]** down your application and restart it so  
**[8:12:15]** mpm run Dev again and restart your  
**[8:12:18]** entire application so you don't run into  
**[8:12:20]** any problems and I'm going to go back in  
**[8:12:21]** my product uh card right here okay there  
**[8:12:26]** we go so I have my image right here so  
**[8:12:28]** now let's go ahead and let's add some  
**[8:12:30]** class names so class name for this image  
**[8:12:33]** is going to be aspect d square object D  
**[8:12:36]** cover and rounded DMD like that there we  
**[8:12:41]** go so now it looks better perfect and  
**[8:12:43]** what I want to do now is I want to  
**[8:12:44]** create uh a space for our icons to show  
**[8:12:48]** when we hover on individual product so  
**[8:12:50]** go ahead and create a div with a class  
**[8:12:52]** name  
**[8:12:54]** opacity uh opacity  
**[8:12:57]** d z by default but when we hover it's  
**[8:13:00]** going to be opacity 100 so what does  
**[8:13:03]** this mean so by default this element is  
**[8:13:05]** going to be hidden but once we do group  
**[8:13:07]** hover it's going to be visible so what's  
**[8:13:10]** group hover well group hover means when  
**[8:13:12]** we hover on this and on this parent  
**[8:13:15]** right here so when I hover anywhere here  
**[8:13:17]** I'm going to show the three icons here  
**[8:13:18]** sorry the two icons the quick preview  
**[8:13:21]** and add to card icon great so let's go  
**[8:13:23]** ahead uh and inside let's just create  
**[8:13:26]** another d class name Flex Gap D X-6 and  
**[8:13:32]** justify D Center like that perfect and  
**[8:13:35]** now inside I have to create a new  
**[8:13:37]** component called icon button like that  
**[8:13:40]** so let's go ahead and do that so I'm  
**[8:13:42]** going to go inside of my UI and create a  
**[8:13:45]** new file icon Das button. DSX like this  
**[8:13:51]** and this is going to be well a simpler  
**[8:13:53]** one so let's go ahead and write the uh  
**[8:13:55]** shorthand icon button like that uh and  
**[8:13:59]** it's going to render a  
**[8:14:01]** button uh let's go ahead and give it an  
**[8:14:03]** on click which is going to be on click  
**[8:14:06]** we're going to add that uh let's go  
**[8:14:08]** ahead and give it a class name which is  
**[8:14:10]** going to use the libs so CN like that  
**[8:14:13]** the default class is going to be rounded  
**[8:14:16]** D full Flex items D Center justify D  
**[8:14:20]** Center BG Das white border Shadow DMD  
**[8:14:27]** uh we're going to have a padding of two  
**[8:14:29]** on Hover we're going to scale to 110 and  
**[8:14:33]** transition like that uh so let me just  
**[8:14:35]** collapse this classes just a bit uh  
**[8:14:38]** actually  
**[8:14:39]** yeah I can't collapse them but I can do  
**[8:14:43]** uh this there we go okay so now you can  
**[8:14:46]** see everything Sur rounded full Flex  
**[8:14:48]** item Center justify Center B wi border  
**[8:14:50]** Shadow MD padding to hover scale and  
**[8:14:53]** transition perfect uh and I'm also going  
**[8:14:56]** to passing the class name which is the  
**[8:14:58]** prop we're also going to have and inside  
**[8:15:00]** I'm going to have an icon so let's go  
**[8:15:02]** ahead and add those props now so  
**[8:15:05]** interface icon button props like this is  
**[8:15:09]** going to have an on click which is  
**[8:15:10]** optional it's going to be a mouse event  
**[8:15:13]** handler which you can import from react  
**[8:15:15]** and inside HTML button element like that  
**[8:15:19]** or undefined like that then the icon is  
**[8:15:22]** going to be react. react element like  
**[8:15:25]** that and class name is going to an  
**[8:15:27]** optional string like that so let's go  
**[8:15:29]** ahead and assign that react. FC icon  
**[8:15:32]** button props like that and uh let's  
**[8:15:35]** extract on click icon and class name and  
**[8:15:39]** all of our errors are going to go away  
**[8:15:41]** perfect so now let's go back in our  
**[8:15:44]** product card so we can use those so in  
**[8:15:46]** this first icon button let's go ahead  
**[8:15:48]** and import that so import icon button  
**[8:15:51]** from add/ components slui  
**[8:15:54]** SL icon Das button like that perfect now  
**[8:15:59]** let's go ahead and give this an on click  
**[8:16:01]** of empty like that and icon is going to  
**[8:16:05]** be expand from Lucid react so make sure  
**[8:16:08]** you import that as well uh great so  
**[8:16:13]** expand and we're going to give it a size  
**[8:16:15]** of 20 like that and a class name of  
**[8:16:20]** text- gray- 600 like that so let's see  
**[8:16:23]** how that looks uh looks like I'm not  
**[8:16:26]** seeing anything yet so let me just go  
**[8:16:28]** ahead and debug why this is happening uh  
**[8:16:32]** it's happening because I did not finish  
**[8:16:34]** uh styling this so opacity is zero on  
**[8:16:37]** group opacity is 100 but I did not  
**[8:16:39]** position it so give it a transition  
**[8:16:41]** class an absolute class w- full p uh P  
**[8:16:46]** PX uh 6 like that and  
**[8:16:50]** bottom-5 like that perfect so you can  
**[8:16:53]** see my entire class here and as you can  
**[8:16:56]** see now when I hover I have this icon  
**[8:16:59]** popping up perfect so I'm going to go  
**[8:17:01]** ahead and copy this icon now like this  
**[8:17:04]** I'm going to copy that and this one is  
**[8:17:06]** going to be shopping  
**[8:17:09]** cart like that and now I have two icons  
**[8:17:12]** one for to card and one which is going  
**[8:17:14]** to extract sorry is going to expand this  
**[8:17:17]** into a larger view perfect so now that  
**[8:17:19]** we have this uh what we have to do is we  
**[8:17:22]** have to create our description so I'm  
**[8:17:25]** going to go ahead and add a comment for  
**[8:17:28]** description here and let's go ahead and  
**[8:17:31]** create a div inside let's give it a  
**[8:17:33]** class name whoops no class name for so  
**[8:17:35]** it's just going to be a structural div  
**[8:17:37]** which is going to hold a paragraph which  
**[8:17:39]** is going to say data. name so you can  
**[8:17:41]** see how now it says random shirt and  
**[8:17:43]** give this a class name of font semi bold  
**[8:17:47]** text- LG like that and inside another  
**[8:17:50]** one which is going to render the data.  
**[8:17:53]** category. name like that with the class  
**[8:17:56]** name name of text DSM text-  
**[8:18:00]** g-500 uh there we go so now it says  
**[8:18:03]** random shirt and the category shoes  
**[8:18:05]** right here perfect uh now that I have  
**[8:18:08]** that outside of this div uh go ahead and  
**[8:18:13]** we're going to write the price in here  
**[8:18:15]** so div with a class name Flex items D  
**[8:18:20]** Center and justify Dash uh between like  
**[8:18:23]** that and inside I'm going to add a new  
**[8:18:25]** component called  
**[8:18:28]** currency we don't have it yet but let's  
**[8:18:30]** go ahead and give it a value of data  
**[8:18:32]** question mark price like this of course  
**[8:18:35]** if we save uh we're going to get uh an  
**[8:18:38]** error so let's go ahead and inside of  
**[8:18:40]** our UI create a new file  
**[8:18:42]** currency.  
**[8:18:44]** DSX so currency like this and inside uh  
**[8:18:49]** I'm going to give a div with the class  
**[8:18:51]** name of font semibold and I'm going to  
**[8:18:54]** run the format so before I do that I  
**[8:18:57]** have to create the format first so we  
**[8:18:59]** already did that uh in our uh the  
**[8:19:03]** dashboard so go ahead in your lips here  
**[8:19:05]** in UDS and you can just copy this format  
**[8:19:08]** right here and paste it here there we go  
**[8:19:11]** so now you can use that format inside  
**[8:19:13]** form.  
**[8:19:15]** format uh number value and we're going  
**[8:19:19]** to get the value from our props right  
**[8:19:21]** here so let's go ahead and Define that  
**[8:19:24]** interface currency  
**[8:19:28]** props value will either be a string or a  
**[8:19:32]** number like that and assign those props  
**[8:19:35]** so react. FC currency props there we go  
**[8:19:39]** uh so we have that now and now we can  
**[8:19:41]** import this currency the same way with  
**[8:19:44]** did uh with the icon Bon so currency and  
**[8:19:47]** currency like that there we go and now  
**[8:19:51]** you can see uh the price here but what  
**[8:19:53]** this can cause is hydration errors so  
**[8:19:56]** I'm going to go inside the currency  
**[8:19:57]** right here I'm going to mark this as use  
**[8:20:01]** client and I'm going to create the good  
**[8:20:03]** old is mounted trick so is mounted set  
**[8:20:06]** is mounted is going to be equal to use  
**[8:20:08]** state from react default value is going  
**[8:20:11]** to be  
**[8:20:12]** false like that uh use effect from react  
**[8:20:16]** as well don't forget the dependency  
**[8:20:19]** array here set is mounted to True like  
**[8:20:23]** that and if it's not mounted in that  
**[8:20:25]** case return null perfect and now that we  
**[8:20:29]** have that you can see for a split second  
**[8:20:32]** the price is not loaded and then it  
**[8:20:33]** loads great so that's exactly uh what I  
**[8:20:37]** wanted with the product card right here  
**[8:20:40]** uh and we officially finished that of  
**[8:20:41]** course we'll have to go back later uh to  
**[8:20:44]** create some uh activity here when we  
**[8:20:46]** click on the expand when we click on the  
**[8:20:48]** shopping cart uh Etc uh nevertheless we  
**[8:20:52]** also finished our product list if I'm  
**[8:20:55]** not mistaken  
**[8:20:57]** so let me just go here to confirm that  
**[8:20:59]** yes we have finished our product list uh  
**[8:21:02]** and now uh what we can do is uh well we  
**[8:21:06]** can go ahead and add another product  
**[8:21:08]** just for fun so I'm going to go here and  
**[8:21:10]** add a new product just so we can have a  
**[8:21:13]** better look of our store so I'm going to  
**[8:21:15]** go here I don't know uh let me choose a  
**[8:21:18]** suit so I'm going to choose suits like  
**[8:21:21]** this I'm going to go ahead uh and I'm  
**[8:21:24]** going to wait for this to upload and  
**[8:21:27]** then I'm going to click done I'm going  
**[8:21:28]** to name this navy suit like that it's  
**[8:21:32]** going to be  
**[8:21:33]** $199 I'm going to choose some completely  
**[8:21:36]** random uh stuff here and click create  
**[8:21:39]** like that I'm going to refresh here uh  
**[8:21:43]** and there we go the navy suit now uh  
**[8:21:45]** appears here  
**[8:21:47]** perfect yeah one thing that just looks  
**[8:21:49]** weird is that this looks very close to  
**[8:21:51]** my footer so let's go back in my page  
**[8:21:53]** that PSX and you can see here I have  
**[8:21:55]** this dip which wraps the billboard and  
**[8:21:57]** we close it right here so let's not do  
**[8:21:59]** that let's instead close it and unwrap  
**[8:22:02]** both of these things inside my homepage  
**[8:22:04]** right here and there we go now the space  
**[8:22:07]** looks much much better great so now uh  
**[8:22:10]** I'm going to go ahead and I'm going to  
**[8:22:11]** implement the individual page  
**[8:22:14]** view so let's create the individual  
**[8:22:16]** product page in order to do that first  
**[8:22:18]** let's go back in our product card and we  
**[8:22:20]** have to add a redirect when the user  
**[8:22:22]** clicks on this to get redirected to the  
**[8:22:24]** individual product page so we going to  
**[8:22:26]** go ahead and write a constant handle  
**[8:22:29]** click which is going to be an arrow  
**[8:22:31]** function and it's going to call the  
**[8:22:34]** router so we need a router const Router  
**[8:22:36]** is equal use router from next SL  
**[8:22:38]** navigation like that and router. push go  
**[8:22:42]** ahead and point into slash products  
**[8:22:45]** slash  
**[8:22:48]** data question mark. ID like that perfect  
**[8:22:53]** and let's add that to this onclick  
**[8:22:57]** right here to the main app great and now  
**[8:23:00]** when I click on something you can see uh  
**[8:23:02]** I'm going to be redirected to a404 so  
**[8:23:05]** let's go ahead and let's resolve that  
**[8:23:07]** again make sure you have your dashboard  
**[8:23:08]** running so you can see it's right here  
**[8:23:09]** on local Hol 3000 and this is on  
**[8:23:12]** 31 in the app folder in the routes I'm  
**[8:23:14]** going to create a new folder uh it's  
**[8:23:17]** going to be called  
**[8:23:19]** products uh like that my apologies not  
**[8:23:22]** products but product so product and in  
**[8:23:26]** inside create a new file product  
**[8:23:30]** ID like that and inside a new page.  
**[8:23:34]** DSX let's go ahead and let's call this  
**[8:23:38]** product page written a div individual  
**[8:23:42]** product like that and now if you  
**[8:23:45]** refresh uh so you're still getting the  
**[8:23:47]** error uh let's see why so product  
**[8:23:49]** product ID let's go back in components  
**[8:23:52]** uh  
**[8:23:53]** UI product card so yeah redirected to SL  
**[8:23:57]** products instead it's just individual  
**[8:24:01]** product and just go back to the homepage  
**[8:24:04]** and click now and there we go now it  
**[8:24:07]** says individual product so in the handle  
**[8:24:09]** click in the product card component make  
**[8:24:11]** sure that you redirect to/ product data  
**[8:24:13]** ID and make sure that your folder in  
**[8:24:15]** routes is product not products and  
**[8:24:18]** inside you have a product ID and inside  
**[8:24:20]** of that you have a page. DSX like that  
**[8:24:23]** perfect let's go ahead and create uh an  
**[8:24:26]** interface so interface product page  
**[8:24:29]** props is going to have params which have  
**[8:24:32]** the product ID which is going to be a  
**[8:24:34]** string let's go ahead and assign that so  
**[8:24:37]** react FC product page props and go ahead  
**[8:24:41]** and extract the params perfect now that  
**[8:24:43]** we have the params we can go ahead uh  
**[8:24:46]** and let's first uh fetch the let's fetch  
**[8:24:50]** the suggested products for this  
**[8:24:52]** individual product so we're going to use  
**[8:24:54]** the same category so I'm going to go  
**[8:24:55]** ahead right here and I'm going to write  
**[8:24:58]** con suggested products is going to be  
**[8:25:01]** equal to a weit which means that this  
**[8:25:03]** has to be a  
**[8:25:04]** sync like that and we're going to call  
**[8:25:07]** get products from actions get products  
**[8:25:11]** and inside add the category ID and use  
**[8:25:14]** parents sorry product question mark.  
**[8:25:19]** category question mark. ID but I just  
**[8:25:21]** realized that I made a mistake because I  
**[8:25:23]** don't have the product so go ahead and  
**[8:25:24]** write con product  
**[8:25:28]** and just make it an empty object for now  
**[8:25:31]** and what we're going to do is we are  
**[8:25:32]** going to go ahead and uh create a  
**[8:25:34]** function to fetch the individual product  
**[8:25:37]** so let's go ahead and let's go in our  
**[8:25:40]** actions copy the get products sorry you  
**[8:25:44]** can copy the get billboard so copy get  
**[8:25:46]** billboard and rename it to get- product  
**[8:25:50]** like that and instead of SL Billboards  
**[8:25:53]** it's going to be slash products  
**[8:25:56]** there we go and rename this to get  
**[8:25:58]** products perfect and re change the  
**[8:26:01]** return type to one individual product  
**[8:26:04]** like that and everything else can stay  
**[8:26:06]** the same and now that you have that go  
**[8:26:07]** back to page and replace this empty  
**[8:26:09]** object with await get  
**[8:26:13]** product and let's see why we're not  
**[8:26:16]** getting that so get product right  
**[8:26:18]** here uh yeah I renamed it so instead of  
**[8:26:22]** get product it's individual get product  
**[8:26:24]** my apologies so get product is the  
**[8:26:27]** constant name and that's what we export  
**[8:26:30]** let's go ahead and try again get product  
**[8:26:33]** so not get products but get individual  
**[8:26:35]** product so we have both get products and  
**[8:26:37]** get product but for this one we need uh  
**[8:26:40]** the get product first and we're going to  
**[8:26:41]** use the rams. store ID uh sorry do  
**[8:26:46]** product ID so we get the product that  
**[8:26:49]** the user actually clicked on and then  
**[8:26:51]** using the category that product has  
**[8:26:53]** we're going to load all the other  
**[8:26:54]** products perfect so let's go ahead and  
**[8:26:56]** give this a class name of BG Das white  
**[8:27:00]** let's go ahead and add a  
**[8:27:02]** container from at components uh UI  
**[8:27:08]** container and inside create a div with a  
**[8:27:11]** class name PX -4 py -10 SN px-6 and  
**[8:27:16]** large px-8 so different padding  
**[8:27:19]** depending on The View part inside create  
**[8:27:21]** a div with a class name LG grid LG grid  
**[8:27:26]** - calls -2 LG items D start and LG Gap D  
**[8:27:31]** x-8 like that and inside of that uh  
**[8:27:35]** we're going to go ahead I'm just going  
**[8:27:37]** to leave a comment gallery and for now  
**[8:27:39]** create a div Gallery like that and in  
**[8:27:44]** here create a new div the class name  
**[8:27:47]** mt-10 px- 4 small  
**[8:27:51]** mt-16 uh small bx-  
**[8:27:55]** Z p x-0 and large mt- Z like that and  
**[8:28:00]** inside I'm going to leave a comment and  
**[8:28:01]** write info and for now just go ahead and  
**[8:28:04]** write info so that's going to be the  
**[8:28:07]** product gallery and this is going to be  
**[8:28:09]** the color uh the product info like this  
**[8:28:11]** and if you extract you can see how it's  
**[8:28:13]** side by side but on small devices it's  
**[8:28:15]** going to be one below each other great  
**[8:28:17]** so I'm going to zoom out a little bit so  
**[8:28:19]** it's side by side uh  
**[8:28:22]** great whoops uh and now my uh let me  
**[8:28:26]** just okay uh what I want to do now is I  
**[8:28:29]** want to find a way to render the  
**[8:28:30]** suggested products because we already  
**[8:28:32]** have the components we need for that so  
**[8:28:34]** we can do that first so uh go outside of  
**[8:28:37]** this div right  
**[8:28:39]** here write an  
**[8:28:42]** HR give it a class name of uh  
**[8:28:46]** my10 like that and render the product  
**[8:28:49]** list from at/ components product list  
**[8:28:53]** give it a title of related items and  
**[8:28:56]** items suggested products like that and  
**[8:29:00]** there we go you can see how now uh all  
**[8:29:03]** of these are in the same category as uh  
**[8:29:06]** well we only have these two right so  
**[8:29:07]** it's a bit hard to see but when I click  
**[8:29:09]** on an AV suit you can see that it shows  
**[8:29:11]** all the items in that same category  
**[8:29:13]** which is the shoes but if I add uh  
**[8:29:16]** another category let's say I do that now  
**[8:29:18]** so I'm going to go here and I'm going to  
**[8:29:19]** add a new category uh called I don't  
**[8:29:22]** know uh glasses like this with a  
**[8:29:24]** billboard of test  
**[8:29:26]** and click  
**[8:29:28]** create and I'm going to go ahead to my  
**[8:29:30]** products and I'm going to change that  
**[8:29:32]** random shirt is going to have a  
**[8:29:34]** different category so it's going to have  
**[8:29:36]** glasses I'm going to click save changes  
**[8:29:38]** here so now I have two products each of  
**[8:29:41]** them has a different category and I'm  
**[8:29:43]** just going to refresh  
**[8:29:45]** again okay and we're still getting the  
**[8:29:47]** same thing uh let's see uh why is that  
**[8:29:51]** happening okay so when I click here okay  
**[8:29:53]** it's still the same thing uh let's go  
**[8:29:55]** ahead and let me figure out why exactly  
**[8:29:57]** is this  
**[8:30:00]** happening well I think I found a reason  
**[8:30:02]** why it's happening let's go in our get  
**[8:30:04]** products right here you can see that I  
**[8:30:06]** generated this URL constant but I never  
**[8:30:08]** use it I only use this URL which loads  
**[8:30:11]** all products let's go ahead and try  
**[8:30:13]** loading just this so inside get products  
**[8:30:15]** I'm using this constant Qs stringify URL  
**[8:30:18]** where I actually add the parameters and  
**[8:30:20]** there we go now it's a different result  
**[8:30:22]** so now if I click on navy suit you can  
**[8:30:24]** see it only loads the item  
**[8:30:26]** which right now is only the navy suit  
**[8:30:28]** right here perfect so great that is done  
**[8:30:30]** now let's go ahead and let's create our  
**[8:30:33]** Gallery component so inside of here I'm  
**[8:30:36]** going to replace this comment and this  
**[8:30:37]** div with the actual Gallery component  
**[8:30:40]** right now nothing should be visible  
**[8:30:42]** because there's no way uh for us because  
**[8:30:44]** we don't have the component uh okay and  
**[8:30:47]** I'm already going to go ahead and pass  
**[8:30:49]** in the images so I'm going to write  
**[8:30:50]** product. images like that and now let's  
**[8:30:54]** go inside of our components and create a  
**[8:30:56]** new folder called Gallery because it's  
**[8:30:59]** going to be consisted of multiple items  
**[8:31:02]** inside create a new file uh index. PSX  
**[8:31:06]** and go ahead and write the gallery like  
**[8:31:08]** that and just return a div Gallery like  
**[8:31:11]** that go back into page and feel free to  
**[8:31:13]** import that component so import uh  
**[8:31:16]** gallery from s/ components Gallery like  
**[8:31:19]** that and then it still just says Gallery  
**[8:31:23]** great now go back into components get  
**[8:31:25]** Gallery index. DSX and we have to  
**[8:31:28]** install a package headless UI so we're  
**[8:31:30]** going to use headless UI instead of Ric  
**[8:31:32]** just so we practice a bit with different  
**[8:31:34]** Technologies mpm install at headless UI  
**[8:31:38]** uh SL react so make sure you have this  
**[8:31:41]** package and it click install like that  
**[8:31:44]** and once it's  
**[8:31:45]** done I'm going to rerun my  
**[8:31:48]** application okay now that I have that uh  
**[8:31:51]** I'm going to mark this as use client  
**[8:31:54]** like that and I'm going to import tab  
**[8:31:57]** from at headless UI react like that I'm  
**[8:32:01]** going to import  
**[8:32:04]** image from next image and I'm going to  
**[8:32:08]** import image as image type from add/  
**[8:32:14]** types like that perfect and now let's  
**[8:32:17]** write the interface so interface Gallery  
**[8:32:20]** props is going to have an images which  
**[8:32:22]** is an image array sorry image type array  
**[8:32:26]** like that let's go ahead and assign that  
**[8:32:28]** so react. FC it's going to have a  
**[8:32:31]** gallery props like that images great and  
**[8:32:35]** now we can start working so instead of a  
**[8:32:37]** div we're going to render tab. group  
**[8:32:40]** like that we're going to give it a  
**[8:32:42]** property as div and the class name of  
**[8:32:45]** flex flex-all D  
**[8:32:49]** reverse okay now inside I'm going to  
**[8:32:52]** give it a class  
**[8:32:54]** name of MX - AO mt-6 hidden w- full Max  
**[8:33:00]** dw-2 XL SM block and  
**[8:33:05]** LG oops  
**[8:33:08]** LG is going to be Max dw- none like that  
**[8:33:13]** great and inside I'm going to add a tab.  
**[8:33:16]** list like that let's go ahead and give  
**[8:33:19]** this sorry it's a capital list so list  
**[8:33:22]** with a capital l like that and let's  
**[8:33:24]** give this a class name of grid grid  
**[8:33:27]** ds-4 and GAP D6 like that and inside I'm  
**[8:33:33]** going to go ahead and run the images.  
**[8:33:36]** map which holds the individual image  
**[8:33:39]** like that and we're going to return  
**[8:33:40]** another component Gallery tab which we  
**[8:33:43]** have to create so give it a key of  
**[8:33:45]** image. ID and an image of image like  
**[8:33:49]** that if we save obviously we're going to  
**[8:33:51]** get an error let's go ahead uh and let's  
**[8:33:54]** resolve this so in the gallery create a  
**[8:33:56]** new file  
**[8:33:58]** Gallery Das tab.  
**[8:34:01]** DSX Gallery tab like that I'm just going  
**[8:34:05]** to quickly return uh a div inside so div  
**[8:34:11]** oops Gallery tab let's go back inside  
**[8:34:15]** the gallery index and just import that  
**[8:34:18]** or we can import it here because it's  
**[8:34:20]** it's right  
**[8:34:22]** here like  
**[8:34:24]** that okay  
**[8:34:26]** and let's continue developing inside uh  
**[8:34:28]** the gallery tab right here so first  
**[8:34:30]** let's grab our image so import image  
**[8:34:32]** from next image like that let's import  
**[8:34:36]** the tab from headless UI react let's  
**[8:34:39]** import  
**[8:34:41]** CN from at Libs utils and let's import  
**[8:34:46]** image from types but let's remap it to  
**[8:34:49]** as image type like that perfect now  
**[8:34:53]** let's create the interface Gallery tab  
**[8:34:56]** props it's going to take an image which  
**[8:34:58]** is a type of image  
**[8:35:00]** type whoops image type like this make  
**[8:35:03]** sure you uh fix this typo right here and  
**[8:35:06]** go ahead and assign this props so react.  
**[8:35:08]** FC Gallery tab props and add that image  
**[8:35:13]** right here perfect now instead of having  
**[8:35:15]** a div inside we're going to have the  
**[8:35:18]** individual tab like that let's go ahead  
**[8:35:21]** and give this a class  
**[8:35:23]** name of relative Flex aspect d square  
**[8:35:28]** cursor Das pointer items D Center  
**[8:35:32]** justify D Center rounded DMD and BG D  
**[8:35:37]** white okay and inside uh we're going to  
**[8:35:40]** go ahead and open a render function like  
**[8:35:42]** this so open parenthesis and immediately  
**[8:35:45]** the structure  
**[8:35:47]** selected like that and go a uh go  
**[8:35:52]** ahead and return this like that return a  
**[8:35:56]** div  
**[8:35:58]** whoops like this inside open a span like  
**[8:36:04]** that and give this a class name of  
**[8:36:07]** absolute h- full w- full aspect d square  
**[8:36:13]** inser d0 overflow D hidden and rounded  
**[8:36:19]** DMD and inside we're going to go ahead  
**[8:36:21]** and render the image component which we  
**[8:36:24]** imported from next image give it a fill  
**[8:36:27]** property source is going to be image.  
**[8:36:29]** URL like that alt is going to be empty  
**[8:36:32]** and class name is going to be object D  
**[8:36:35]** cover object D Center like  
**[8:36:39]** that uh great and below that outside of  
**[8:36:42]** this spam create another spam component  
**[8:36:46]** uh which is also going to be a  
**[8:36:47]** self-closing component and we're going  
**[8:36:49]** to use this to create the Border uh  
**[8:36:52]** around the around the single tab let's  
**[8:36:54]** go ahead and write class name CN like  
**[8:36:59]** that absolute inset d0 rounded DMD  
**[8:37:04]** ring-2 ring- offset  
**[8:37:07]** D2 like that comma selected ring- black  
**[8:37:14]** otherwise ring-  
**[8:37:16]** transparent  
**[8:37:18]** great uh perfect now let's go ahead uh  
**[8:37:22]** and let's see uh okay so this looks like  
**[8:37:24]** that now uh I'm going to continue  
**[8:37:26]** developing before I uh debug this so  
**[8:37:29]** let's go ahead now and let's go back in  
**[8:37:31]** our Gallery in the index right  
**[8:37:34]** here uh and let's see where we added the  
**[8:37:37]** gallery actually so inside this page  
**[8:37:39]** Gallery product. images uh okay so we  
**[8:37:44]** have the images obviously okay let's  
**[8:37:46]** just continue developing from here so uh  
**[8:37:50]** outside of this div right here which  
**[8:37:52]** holds the tab list go ahead and create  
**[8:37:54]** tab do  
**[8:37:56]** panels like that and give this a class  
**[8:38:00]** [Music]  
**[8:38:01]** name of aspect Das Square w- full like  
**[8:38:07]** that and inside you're going to go ahead  
**[8:38:09]** and iterate our images again so images  
**[8:38:11]** that map a single image like that tab.  
**[8:38:16]** panel like that it's going to have a key  
**[8:38:20]** of image.  
**[8:38:22]** ID and a div inside with a class class  
**[8:38:25]** name the class name uh is going to be  
**[8:38:29]** aspect d square relative  
**[8:38:32]** h-  
**[8:38:34]** w-o SM rounded dlg overflow D hidden  
**[8:38:40]** like that and inside we're going to  
**[8:38:43]** render the image  
**[8:38:45]** component like that let's give it a fi  
**[8:38:47]** property source is going to be image.  
**[8:38:50]** URL and ALT is going to be image like  
**[8:38:53]** this and class name is going to be  
**[8:38:54]** object d cover object D Center like that  
**[8:38:58]** all right so we have the big gallery now  
**[8:39:00]** but something's going on with the  
**[8:39:02]** gallery tab right here it's not  
**[8:39:04]** rendering properly uh you can see how  
**[8:39:06]** it's responsive but let's see why my  
**[8:39:08]** gallery tab is not working so first  
**[8:39:11]** things first let's check uh if  
**[8:39:13]** everything is okay here so the MX out is  
**[8:39:17]** correct mt6 is correct hidden uh yes we  
**[8:39:22]** want it to be hidden but on small it  
**[8:39:24]** should be blocked  
**[8:39:26]** correct uh this seems correct class name  
**[8:39:29]** grid grid calls 4 Gap six okay let's go  
**[8:39:32]** inside the gallery tab uh to see what's  
**[8:39:34]** going on there so we have the relative  
**[8:39:36]** Plex aspect oh it should be aspect  
**[8:39:39]** square like this there we go so my  
**[8:39:42]** aspect was mistyped there we go and now  
**[8:39:45]** I can click on this one and it focuses  
**[8:39:47]** on this one perfect so we uh finished  
**[8:39:50]** our Gallery great and we going to reuse  
**[8:39:53]** this Gallery uh for the model as well  
**[8:39:55]** now let's go ahead and do this info on  
**[8:39:57]** the side so let's go ahead and let's go  
**[8:40:00]** back in our individual page right here  
**[8:40:02]** where we have the info and I'm going to  
**[8:40:04]** replace the comment and this with the  
**[8:40:06]** info component and I'm going to go ahead  
**[8:40:09]** and pass the data here so data is going  
**[8:40:11]** to be product like that let's go inside  
**[8:40:15]** of our components and create a new file  
**[8:40:17]** info. DSX like that so F sfc info like  
**[8:40:23]** that and let's go ahead and build these  
**[8:40:26]** components so first I want to give it  
**[8:40:27]** the  
**[8:40:28]** props interface info props data is going  
**[8:40:32]** to be product from types like that let's  
**[8:40:36]** go ahead and assign this so react. FC  
**[8:40:40]** info props like that and just D  
**[8:40:42]** structure the data like that perfect uh  
**[8:40:46]** and now I'm just going to go ahead and  
**[8:40:47]** render a div inside like that let's go  
**[8:40:50]** back to the individual page and just  
**[8:40:52]** like we did with gallery now let's do  
**[8:40:54]** with the in  
**[8:40:55]** and just from info like that great now  
**[8:40:59]** let's continue developing so let's give  
**[8:41:01]** it a heading right here which is going  
**[8:41:03]** to render data.  
**[8:41:04]** name so there we go now it says navy  
**[8:41:07]** suit right here and let's give this a  
**[8:41:09]** class  
**[8:41:10]** name of text D3 Exel font D bold text-  
**[8:41:16]** gray-  
**[8:41:17]** 900 and that should be it and just font  
**[8:41:20]** Das bold was my uh typo apologies all  
**[8:41:24]** right and now below that create a div  
**[8:41:27]** with a class name of mt3 so we separated  
**[8:41:31]** from the title Flex items D end and  
**[8:41:34]** justify Dash between like that okay so  
**[8:41:37]** that was just some positioning now  
**[8:41:39]** inside open a paragraph with a class  
**[8:41:41]** name of uh txt-2 Exel text- gray- 900  
**[8:41:46]** and go ahead and render the currency  
**[8:41:48]** from at uh from slui currency but I'm  
**[8:41:52]** going to change it to components like  
**[8:41:54]** this and give this a value of data.  
**[8:41:58]** price there we go so now it says the  
**[8:42:00]** price nicely perfect uh and outside of  
**[8:42:03]** this div go ahead and create an HR  
**[8:42:05]** element and give it the class name of  
**[8:42:08]** my4 so from both top and bottom it's  
**[8:42:10]** going to be a little bit separated  
**[8:42:12]** perfect and go ahead and create a div  
**[8:42:14]** here with the class  
**[8:42:18]** name of flex items Center Gap dx-4 like  
**[8:42:23]** that and it's going to have an H3  
**[8:42:26]** element inside and it's going to says  
**[8:42:28]** size like this let's give this H3  
**[8:42:31]** element some props sorry some classes so  
**[8:42:34]** font semi bold and text- black like  
**[8:42:39]** that and let's give it a div which is  
**[8:42:42]** going to render data do size do value  
**[8:42:46]** like that or you can change it to name  
**[8:42:49]** uh regarding on what you prefer so  
**[8:42:51]** whatever you think is better for user  
**[8:42:53]** experience here great now outside of uh  
**[8:42:56]** this div right here you can go ahead and  
**[8:42:58]** actually copy this so I'm going to copy  
**[8:43:00]** and paste like that and we're going to  
**[8:43:01]** change the size uh to be color like this  
**[8:43:05]** but instead of just rendering this we're  
**[8:43:07]** actually going to render uh a nice  
**[8:43:09]** little uh Circle which is going to show  
**[8:43:12]** the actual color so go ahead and write  
**[8:43:13]** class  
**[8:43:14]** name h-6 w-6 rounded D full border  
**[8:43:20]** border D gray- 600 and give it a style  
**[8:43:24]** of back ground color is going to be data  
**[8:43:27]** do color. value so this one needs to be  
**[8:43:30]** value great and now let's check if I go  
**[8:43:34]** ahead and change my navy suit color I'm  
**[8:43:36]** going to create a color here and I'm  
**[8:43:39]** going to add a new color and I'm going  
**[8:43:41]** to call this I don't know something else  
**[8:43:44]** and let's just enter a random color here  
**[8:43:46]** and create that and I'm going to go in  
**[8:43:49]** my product now here I'm going to go into  
**[8:43:51]** my navy suit I'm going to update it and  
**[8:43:54]** I will change that to that new color and  
**[8:43:56]** save the  
**[8:43:59]** changes okay and now if I refresh  
**[8:44:03]** here let's see there we go so after a  
**[8:44:06]** hard I have to refresh a couple of times  
**[8:44:08]** and then it works perfect so let's just  
**[8:44:12]** go ahead and wrap both of these items  
**[8:44:14]** this one that shows the size and this  
**[8:44:15]** one that shows the color into another  
**[8:44:17]** div so I'm going to open a div here and  
**[8:44:19]** encapsulate both of those like that so  
**[8:44:23]** we can indent them and give this do a  
**[8:44:25]** class name of flex flex-all Gap dy- 6  
**[8:44:30]** like this there we go okay that looks uh  
**[8:44:33]** better and I have a typo here so font  
**[8:44:35]** there semi bold here and semi bold here  
**[8:44:38]** there we go now the size is darkened uh  
**[8:44:40]** like that perfect now I'm going to go  
**[8:44:43]** ahead I'm going to go uh just outside  
**[8:44:45]** this div create a new div with a class  
**[8:44:48]** name of mt10 flex items D Center and GAP  
**[8:44:52]** D x-3 like that and I'm going to add a  
**[8:44:55]** button component so go ahead and import  
**[8:44:58]** that from /ui button or from SL  
**[8:45:00]** components like this and let's go ahead  
**[8:45:04]** uh and just write add to cart like this  
**[8:45:09]** and let's add a shopping cart from Lucid  
**[8:45:13]** react so make sure you import the  
**[8:45:15]** shopping cart from Lucid react and while  
**[8:45:17]** I'm here I'm also going to mark this as  
**[8:45:18]** use  
**[8:45:20]** client like that and let's give some  
**[8:45:23]** class names to these buttons so class  
**[8:45:25]** name right here is going to be Flex  
**[8:45:28]** items D Center and GAP dx-2 like that  
**[8:45:31]** there we go now it looks better perfect  
**[8:45:33]** and let's see how this looks when I  
**[8:45:34]** Collapse there we go so it's completely  
**[8:45:37]** responsive beautiful uh what we're going  
**[8:45:39]** to do now is uh we're going to create  
**[8:45:43]** the individual uh category  
**[8:45:46]** screen let's continue and let's create  
**[8:45:48]** the individual category page so right  
**[8:45:50]** now if I click on glasses or shoes I get  
**[8:45:53]** a 404 so let's go ahead and and resolve  
**[8:45:55]** that I'm going to close everything and  
**[8:45:57]** inside of my app folder inside the  
**[8:45:58]** routes I'm going to create a new folder  
**[8:46:00]** called category and inside of there I'm  
**[8:46:03]** going to create a new folder category ID  
**[8:46:06]** like that great and inside of there I'm  
**[8:46:08]** going to create the page. DSX let's go  
**[8:46:11]** ahead and call this category page like  
**[8:46:14]** that and create a div category like that  
**[8:46:18]** so now if I click on glasses let's see  
**[8:46:20]** that works the reason that works is  
**[8:46:21]** because in main nav uh you can see that  
**[8:46:24]** the h is SL category SL category ID so  
**[8:46:27]** don't have a title here make sure this  
**[8:46:29]** category matches the folder name right  
**[8:46:32]** here great now let's go ahead and add  
**[8:46:34]** the props for this so interface category  
**[8:46:37]** page  
**[8:46:39]** props it's going to have params of  
**[8:46:42]** category ID which is a string like that  
**[8:46:46]** and it's going to have search params  
**[8:46:48]** because we'll be able to filter by color  
**[8:46:50]** ID and by size  
**[8:46:53]** ID great and let's also add the export  
**[8:46:57]** con  
**[8:46:59]** revalidate so we don't have any cash  
**[8:47:01]** here great now let's go ahead and assign  
**[8:47:03]** these props so  
**[8:47:05]** react FC category page props like that  
**[8:47:10]** and let's extract the params and search  
**[8:47:12]** perams perfect now let's go ahead and  
**[8:47:14]** fetch the products by these filters and  
**[8:47:17]** the category so con products are equal  
**[8:47:20]** to A8 get products and before we do that  
**[8:47:23]** we have to add a sync to this function  
**[8:47:27]** and then let's import get products so  
**[8:47:30]** multiple get products from actions get  
**[8:47:32]** products and inside I'm going to go  
**[8:47:34]** ahead and pass the category ID which is  
**[8:47:36]** from pam. category ID I'm going to pass  
**[8:47:38]** in the color ID which is from pams do uh  
**[8:47:41]** sorry from search pam. ID and size ID  
**[8:47:45]** from search pam. size ID great now let's  
**[8:47:49]** go ahead and create our actions to get  
**[8:47:51]** the sizes and colors and the individual  
**[8:47:54]** category so let's go ahead and first do  
**[8:47:56]** the sizes so I'm going to go ahead in my  
**[8:47:59]** actions I'm going to copy the categories  
**[8:48:01]** and paste them and rename them get-  
**[8:48:04]** sizes like this uh rename the component  
**[8:48:07]** get sizes sorry the function and instead  
**[8:48:09]** of SL categories it's going to be slash  
**[8:48:11]** sizes like that and change this type to  
**[8:48:14]** size there we go and then you can copy  
**[8:48:16]** and paste that and rename that to get-  
**[8:48:19]** Colors there we go and rename the  
**[8:48:21]** function to get colors and the type to  
**[8:48:24]** color  
**[8:48:25]** like that oh my apologies so the type to  
**[8:48:28]** color and this to slash colors like that  
**[8:48:31]** so same as sizes but here we match the  
**[8:48:34]** colors and let's go ahead and let's  
**[8:48:36]** create uh the want to fetch the  
**[8:48:38]** individual category so copy the uh get  
**[8:48:41]** product right here and rename it get-  
**[8:48:45]** category great and rename this function  
**[8:48:48]** to get category and it's going to be  
**[8:48:50]** slash categories the type is going to be  
**[8:48:53]** category  
**[8:48:55]** and this can stay the same perfect now  
**[8:48:57]** we can go back into our page right here  
**[8:49:00]** and let's go ahead and let's add the  
**[8:49:02]** sizes so con  
**[8:49:05]** sizes is going to be a weight get sizes  
**[8:49:09]** like that const colors is going to be  
**[8:49:13]** await await get colors make sure you  
**[8:49:16]** import that so I forgot to import get  
**[8:49:18]** sizes so let me just uh do that get  
**[8:49:22]** sizes from actions get sizes  
**[8:49:25]** and const category await get category  
**[8:49:29]** rams. category ID like that and make  
**[8:49:32]** sure you import get  
**[8:49:35]** category from actions get category so  
**[8:49:37]** these are the Imports that I have  
**[8:49:39]** perfect uh and now we can go ahead and  
**[8:49:41]** start developing this right here so  
**[8:49:44]** class name vg- white and let's add the  
**[8:49:47]** container here so import that from  
**[8:49:49]** components UI container like  
**[8:49:53]** this and ins inside of the container  
**[8:49:55]** we're going to render our billboard and  
**[8:49:57]** remember each category has a billboard  
**[8:50:00]** attached so we're going to pass in the  
**[8:50:01]** data  
**[8:50:02]** category billboard like this so let's go  
**[8:50:06]** ahead all right so we have an issue here  
**[8:50:08]** and let me just wait a second to resolve  
**[8:50:10]** it so the issue is that we are not  
**[8:50:12]** including uh the billboard in the  
**[8:50:15]** individual get category so go back into  
**[8:50:17]** your dashboard go ahead and find the API  
**[8:50:21]** folder go inside the categories inside  
**[8:50:24]** category ID inside route TS like this  
**[8:50:27]** and find your get function and alongside  
**[8:50:30]** where add  
**[8:50:32]** include category sorry billboard true  
**[8:50:36]** like this and now if I refresh here I  
**[8:50:39]** think that should resolve uh the issue  
**[8:50:42]** there we go so now it says test because  
**[8:50:44]** the category that I'm in which is  
**[8:50:45]** glasses if I go into that category right  
**[8:50:48]** here uses the test billboard perfect so  
**[8:50:51]** that is working correctly so let me just  
**[8:50:53]** change that billboard to the explor the  
**[8:50:56]** glasses  
**[8:50:59]** collection so it looks just a little bit  
**[8:51:01]** better so I'm going to save here and I'm  
**[8:51:03]** going to refresh and there we go explore  
**[8:51:06]** the glasses collection perfect let's go  
**[8:51:08]** ahead and let's continue developing this  
**[8:51:10]** so we added the billboard now let's go  
**[8:51:11]** ahead and write a dip here the class  
**[8:51:14]** name p x-4 SM  
**[8:51:18]** px-6 and LG  
**[8:51:21]** px-8 and PB -24 so we leave some space  
**[8:51:25]** on the bottom inside let's add a class  
**[8:51:28]** name LG grid LG grid D co-5 and LG Gap D  
**[8:51:35]** x-8 like this so I'm going to add a  
**[8:51:38]** commment add mobile filters we're going  
**[8:51:40]** to do that later for now we're going to  
**[8:51:42]** develop the filters on the desktop so  
**[8:51:44]** let's go ahead and write a div here give  
**[8:51:46]** this a class name of hidden LG block so  
**[8:51:49]** while you're developing this make sure  
**[8:51:50]** that you are in desktop view don't  
**[8:51:52]** collapse this too much otherwise you're  
**[8:51:53]** not going to be able to to see what  
**[8:51:54]** you're developing right now inside of  
**[8:51:57]** this div you're going to go ahead and  
**[8:51:58]** add a new filter  
**[8:52:00]** component it doesn't exist yet so we're  
**[8:52:02]** going to get an error if we save the  
**[8:52:04]** file and go ahead and give this a value  
**[8:52:07]** key of size ID and name sizes and data  
**[8:52:12]** is going to be sizes like that if I save  
**[8:52:15]** of course I'm going to get the error so  
**[8:52:16]** let's go ahead and develop this  
**[8:52:17]** component so right here in this folder  
**[8:52:20]** category ID you're going to go ahead and  
**[8:52:22]** create a new folder called components so  
**[8:52:25]** just go inside and create a new folder  
**[8:52:27]** components like this and inside create a  
**[8:52:30]** filter. PSX like that and now go ahead  
**[8:52:33]** and Mark this as use client and just  
**[8:52:36]** write sfc filter like that div filter  
**[8:52:40]** like that and go back into this page  
**[8:52:43]** right here and let's go ahead and import  
**[8:52:45]** this right here so import filter from SL  
**[8:52:49]** components slash filter like that so the  
**[8:52:51]** error in our screen goes away great  
**[8:52:54]** let's continue developing the filter now  
**[8:52:55]** so I'm going to write the interface  
**[8:52:57]** interface filter props we're going to  
**[8:53:00]** have data which can be either size or  
**[8:53:03]** color and it's going to be an array it's  
**[8:53:06]** going to have a name which is a string  
**[8:53:08]** and a value key which is a string as  
**[8:53:10]** well let's go ahead and assign these  
**[8:53:12]** props so react at FC filter props like  
**[8:53:16]** that and extract those so data name and  
**[8:53:20]** value key like that perfect now that we  
**[8:53:22]** have those let's go ahead and add the  
**[8:53:24]** search params so con search  
**[8:53:27]** params in a client component is added  
**[8:53:30]** using use search params from next whoops  
**[8:53:33]** use search params using next navigation  
**[8:53:37]** like that we can go ahead and separate  
**[8:53:38]** these Imports if you want to and after  
**[8:53:41]** that we're going to add the router so  
**[8:53:42]** con router is equal use router from next  
**[8:53:44]** SL  
**[8:53:45]** navigation perfect now let's get the  
**[8:53:47]** currently selected value con selected  
**[8:53:50]** value is going to be search pam.get  
**[8:53:55]** value key like that great now let's go  
**[8:53:59]** ahead and let's create our on click  
**[8:54:01]** function Con on  
**[8:54:04]** click it's going to accept an ID which  
**[8:54:06]** is a type of string like that first  
**[8:54:09]** let's get the current query if it's if  
**[8:54:11]** if any query is available in the URL so  
**[8:54:13]** query sorry conrant is equal to uh Qs so  
**[8:54:17]** we have to import Qs from query-string  
**[8:54:21]** like that let's go ahead and write qs.  
**[8:54:24]** parse search params do to string like  
**[8:54:28]** that great now const query is going to  
**[8:54:31]** be equal to current we're going to add  
**[8:54:33]** the value key and we're going to pass in  
**[8:54:35]** the ID so when the user clicks on any of  
**[8:54:39]** the filters which we're going to render  
**[8:54:40]** here we're going to look what is in the  
**[8:54:42]** current URL and we going to add the new  
**[8:54:45]** filter to that URL great now if current  
**[8:54:50]** value  
**[8:54:51]** key so if the current value key is equal  
**[8:54:54]** to ID in that case that means that user  
**[8:54:56]** clicked on the filter that is currently  
**[8:54:58]** active meaning that the user wants to  
**[8:55:00]** remove that filter so query value key is  
**[8:55:03]** going to be null like this great and now  
**[8:55:06]** let's create a new URL so cons URL is  
**[8:55:08]** qs. stringify URL like that URL is going  
**[8:55:12]** to be  
**[8:55:13]** window.location.href like this and the  
**[8:55:16]** new query and I'm going to add the  
**[8:55:18]** second argument here skip null true like  
**[8:55:22]** that perfect and all that's left is  
**[8:55:24]** router. push URL like that perfect now  
**[8:55:29]** let's go ahead and let's actually  
**[8:55:31]** develop the filters uh so class name is  
**[8:55:34]** going to be  
**[8:55:36]** mb-8 let's go ahead and create H3 here  
**[8:55:39]** give this a class name of text- LG and  
**[8:55:42]** font semi bold and we are going to  
**[8:55:45]** render the name inside so you can see  
**[8:55:46]** how it says sizes right here perfect now  
**[8:55:49]** we're going to add an HR element and  
**[8:55:51]** give this a class name of my- four like  
**[8:55:55]** that give it a div here the class name  
**[8:55:59]** of flex flex-wrap and GAP D2 and inside  
**[8:56:03]** we're going to iterate over the data  
**[8:56:05]** which is either an array of colors or  
**[8:56:07]** filters so take the individual filter  
**[8:56:09]** right here and let's go ahead and  
**[8:56:11]** immediately return a div let's give it a  
**[8:56:13]** key of filter. ID and let's give the  
**[8:56:17]** class name of flex items Das Center like  
**[8:56:20]** that and inside of here I'm going to  
**[8:56:22]** render the button component so you can  
**[8:56:24]** import button from add/ components UI  
**[8:56:26]** button right here and inside I'm going  
**[8:56:29]** to render filter. name like this so you  
**[8:56:32]** can see that I have options of medium  
**[8:56:34]** and large right here for the sizes let's  
**[8:56:37]** go ahead and give this button a dynamic  
**[8:56:39]** class name so class name go ahead and  
**[8:56:42]** use the uh CN library from at lib utils  
**[8:56:46]** which I've added right here and go ahead  
**[8:56:48]** and open parenthesis so the default are  
**[8:56:50]** going to be rounded DMD text- small text  
**[8:56:54]** - gr- 800 p-2 BG D  
**[8:56:59]** white and we're also going to have uh  
**[8:57:03]** border and Border D  
**[8:57:06]** gr-300 like this perfect and the second  
**[8:57:10]** argument inside of here is going to be  
**[8:57:12]** if selected  
**[8:57:14]** value is identical to filter. ID so if  
**[8:57:17]** the current value is selected in that  
**[8:57:19]** case it's going to be BG Das black and  
**[8:57:21]** text- white like this perfect so you can  
**[8:57:24]** see both of these are unselected now but  
**[8:57:26]** we're going to add an onclick right here  
**[8:57:28]** so let's go add on click to this button  
**[8:57:31]** which is going to trigger the on click  
**[8:57:32]** and send the filter. ID there we go so  
**[8:57:35]** I'm going to refresh now I'm going to  
**[8:57:36]** click medium and let's see if anything  
**[8:57:39]** happens looks like Uh something's wrong  
**[8:57:41]** but let's just try again in case okay uh  
**[8:57:44]** looks like something wrong I'm going to  
**[8:57:45]** go ahead and  
**[8:57:47]** debug so I found our issue uh the issue  
**[8:57:50]** is in the button component so let's go  
**[8:57:53]** ahead inside the button component right  
**[8:57:54]** here and we forgot to use the rest of  
**[8:57:56]** the props here so after the ref go ahead  
**[8:57:58]** and just spread the props inside let's  
**[8:58:01]** try now when I click medium right here  
**[8:58:03]** there we go medium is selected and you  
**[8:58:05]** can see that there is an appended URL  
**[8:58:07]** size ID is in my URL if I click again it  
**[8:58:10]** should get removed there we go if I  
**[8:58:12]** click large a new size URL if I click  
**[8:58:15]** medium a different size URL perfect  
**[8:58:17]** that's exactly what we want so now let's  
**[8:58:19]** go back into our page. DSX when we added  
**[8:58:22]** this filter let's go ahead and copy and  
**[8:58:24]** paste this filter and we're going to  
**[8:58:26]** call this color ID and we're going to  
**[8:58:28]** call this uh colors right here and we're  
**[8:58:31]** going to pass in the colors so now we  
**[8:58:33]** should have uh the colors as well so  
**[8:58:35]** black and this random uh value that I've  
**[8:58:38]** added called d a great and both of these  
**[8:58:40]** are a pendant and the size ID and if I  
**[8:58:42]** remove so my URL is constantly changing  
**[8:58:44]** perfect uh great what we have to do now  
**[8:58:46]** is we have to render the products  
**[8:58:48]** depended on these filters right here so  
**[8:58:50]** I'm going to go ahead I'm going to find  
**[8:58:52]** the end of this div uh which holds uh  
**[8:58:55]** this filters right here and I'm going to  
**[8:58:57]** add a new div with the class name of  
**[8:59:00]** mt-6 LG call- span D4 and LG mt- Z and  
**[8:59:06]** inside what I'm going to do is run  
**[8:59:09]** products do uh length is equal to zero  
**[8:59:13]** in that case I'm going to render no  
**[8:59:15]** results so go ahead and import that  
**[8:59:17]** component no results right here and you  
**[8:59:20]** can move it alongside this components so  
**[8:59:22]** that would be if I choose a combination  
**[8:59:24]** there we go so there is no combination  
**[8:59:25]** of large and black so that's why it's no  
**[8:59:27]** results but if I remove one filter you  
**[8:59:29]** can see this goes away and now what's  
**[8:59:31]** going to show is our product so go ahead  
**[8:59:33]** and write a div here give it a class  
**[8:59:35]** name of grid grid ds-1 SM grid Das  
**[8:59:41]** col-2 uh MD grid ds-3 and GAP D4 like  
**[8:59:47]** that and inside what we're going to do  
**[8:59:49]** is products. map  
**[8:59:52]** item go ahead and return the product  
**[8:59:54]** card so just import product card at the  
**[8:59:57]** top of your file right  
**[9:00:00]** here and in here I'm going to go ahead  
**[9:00:02]** and give this a key of item. ID and I'm  
**[9:00:05]** going to give it a data of item like  
**[9:00:07]** this let's go ahead and there we go we  
**[9:00:10]** have a random shirt if I remove this  
**[9:00:12]** filter right here uh well only this  
**[9:00:14]** shirt is still available but if I click  
**[9:00:16]** on shoes for example I think we should  
**[9:00:18]** see the other product there we go and I  
**[9:00:20]** can go ahead and try and play with this  
**[9:00:22]** uh sizes right here and there we go I  
**[9:00:23]** can remove it so this is only available  
**[9:00:25]** in medium so you can go ahead and check  
**[9:00:27]** what you have in your categories in your  
**[9:00:29]** products create many products and create  
**[9:00:31]** many sizes and you're going to have a  
**[9:00:33]** much better experience uh with this uh  
**[9:00:35]** great so we finished that and let's go  
**[9:00:37]** ahead and create the mobile filters  
**[9:00:39]** now so let's go ahead and I'm going to  
**[9:00:42]** find where I left my comment right here  
**[9:00:44]** for mobile filters and I'm going to add  
**[9:00:46]** the mobile filters components which of  
**[9:00:48]** course doesn't exist yet and I'm going  
**[9:00:50]** to give it uh whoops so name It Mobile  
**[9:00:53]** filters I'm I'm going to give it sizes  
**[9:00:55]** sizes and colors colors like that and if  
**[9:00:58]** I save I'm going to get uh an error so  
**[9:01:01]** let's go ahead and let's go inside  
**[9:01:02]** components and create a new file mobile  
**[9:01:04]** Das filters. TSX like this and let's go  
**[9:01:09]** ahead and let's fix this quickly so use  
**[9:01:12]** client like that mobile filters and  
**[9:01:16]** create a div mobile filters like that  
**[9:01:19]** you can go back in the page right here  
**[9:01:21]** and let's import those mobile filters  
**[9:01:23]** the same way we did with filters so  
**[9:01:25]** mobile filters and mobile Dash filters  
**[9:01:27]** like this and the error should now uh go  
**[9:01:30]** away great now let's go ahead you can  
**[9:01:33]** see it's taking space now but we're  
**[9:01:34]** going to fix that go back inside the  
**[9:01:35]** mobile filters and let's go ahead and  
**[9:01:37]** create the interface so interface mobile  
**[9:01:41]** filters  
**[9:01:43]** props we're going to take in the sizes  
**[9:01:46]** which is an array of the type size and  
**[9:01:49]** colors which is an array of the type  
**[9:01:51]** whoops  
**[9:01:54]** color like  
**[9:01:57]** this perfect and now that we have that  
**[9:01:59]** let's go ahead and assign this prop so  
**[9:02:01]** react. FC mobile filter props and let's  
**[9:02:05]** destruct those so sizes and colors like  
**[9:02:08]** that perfect now let's go go ahead and  
**[9:02:10]** create a state which is going to open or  
**[9:02:12]** close this so open set open from use  
**[9:02:16]** state from react let's give it the  
**[9:02:18]** default value of false like this I'm  
**[9:02:21]** just going to separate the Imports and  
**[9:02:23]** I'm going to write a simple function  
**[9:02:24]** const on open which is just going to  
**[9:02:27]** trigger set open to true so I don't have  
**[9:02:29]** to do that every time and const on close  
**[9:02:31]** is going to trigger it to  
**[9:02:33]** false there we go now let's go ahead and  
**[9:02:36]** let's actually create uh the mobile  
**[9:02:38]** filters so instead of using a div we're  
**[9:02:40]** going to add a fragment like this and  
**[9:02:42]** let's add a button from components UI  
**[9:02:44]** button right here and we're going to  
**[9:02:46]** write filters like this and let's go  
**[9:02:49]** ahead and add the plus button uh like  
**[9:02:52]** this from Lucid react  
**[9:02:54]** let's go ahead and give this a size of  
**[9:02:56]** 20 like that and let's give this a class  
**[9:02:59]** name of flex items D Center Gap dx-2 LG  
**[9:03:04]** hidden like  
**[9:03:05]** that all right uh and let's see now when  
**[9:03:08]** I Collapse my screen you can see this is  
**[9:03:10]** only visible uh on mobile so if you're  
**[9:03:12]** still seeing this big thing that I was  
**[9:03:14]** seeing just refresh your page right so  
**[9:03:16]** it should only be available on mobile  
**[9:03:18]** like this so you can collapse your  
**[9:03:19]** screen to look at mobile now uh great  
**[9:03:22]** and add this and click to be on open  
**[9:03:26]** like that perfect now let's go ahead and  
**[9:03:28]** create the dialogue So Below this button  
**[9:03:32]** open a dialogue which you can import  
**[9:03:33]** from headless UI react as I did right  
**[9:03:36]** here okay and let's go ahead and give  
**[9:03:39]** this a prop open to be controlled by our  
**[9:03:41]** open as div class name is going to be  
**[9:03:46]** relative z-40 LG hidden like this and on  
**[9:03:51]** close is going to be on close  
**[9:03:56]** like this there we go now inside of this  
**[9:03:58]** div we're going to go ahead and create  
**[9:04:00]** our background so with a div right here  
**[9:04:05]** with the class name fixed ins set- Z BG  
**[9:04:09]** black B- opacity d25 like this so if I  
**[9:04:14]** try and click on filters you can see how  
**[9:04:16]** I got a background activated great let's  
**[9:04:21]** go ahead and now let's uh position our  
**[9:04:23]** oh yeah so this is a self closing tag so  
**[9:04:25]** you can just do it like  
**[9:04:27]** this great now let's go ahead and add  
**[9:04:29]** the dialogue  
**[9:04:31]** position so what I'm going to do here is  
**[9:04:34]** I'm going to create a new div with the  
**[9:04:36]** class name fix inser Z z-40 and flex so  
**[9:04:39]** this is going to position our overall  
**[9:04:42]** dialogue and inside let's create the  
**[9:04:44]** dialog. panel so you already have  
**[9:04:46]** dialogue imported great and let's go  
**[9:04:49]** ahead and give this some class name so  
**[9:04:51]** class name is going to be relative  
**[9:04:54]** ml- aouto Flex h- full w- full Max dw-  
**[9:05:01]** Xs  
**[9:05:02]** flex-all and we're going to have  
**[9:05:06]** overflow-y oops overflow-y D AO B- white  
**[9:05:12]** p-4 pb-6 and Shadow  
**[9:05:16]** DXL all right so there we go now I have  
**[9:05:19]** you can see how I have a nice little uh  
**[9:05:21]** panel on my right side here here great  
**[9:05:25]** now let's go ahead inside of this  
**[9:05:26]** dialogue panel and let's go ahead and  
**[9:05:28]** add the close button inside so I'm going  
**[9:05:32]** to go ahead and add a div  
**[9:05:36]** here give it a class name of flex items  
**[9:05:40]** Das Center justify Das end npx of four  
**[9:05:44]** and I'm going to use the icon button  
**[9:05:46]** component which we created so make sure  
**[9:05:48]** you import the icon button from right  
**[9:05:50]** here and let's go ahead and give this an  
**[9:05:52]** icon X which you can import from Lucid  
**[9:05:56]** react so I'm just going to reorder these  
**[9:05:58]** components a little bit and headless UI  
**[9:06:01]** is also with there so from Lucid react  
**[9:06:02]** we have the plus and the X so let's go  
**[9:06:04]** ahead and let's use uh the X right  
**[9:06:07]** here let's go ahead and give it a size  
**[9:06:10]** of 15 like this and let's give this icon  
**[9:06:13]** button on click on close so there we go  
**[9:06:16]** you can see a little button in here and  
**[9:06:18]** when I click it closes this navigation  
**[9:06:19]** bar sorry the drawer uh great now let's  
**[9:06:23]** go ahead and actually render the filters  
**[9:06:26]** here so for that we're going to use a  
**[9:06:28]** div with a class name of  
**[9:06:31]** p-4 and inside we're going to reuse our  
**[9:06:34]** filter from do/ Filter so make sure you  
**[9:06:36]** import that as well so it's the thing we  
**[9:06:38]** just created and added in the main page  
**[9:06:41]** so you can actually go ahead and just  
**[9:06:43]** copy this uh right here and go here and  
**[9:06:47]** paste it here there we go and you should  
**[9:06:49]** have the very same thing available there  
**[9:06:51]** we go so now you have the colors of  
**[9:06:53]** medium and  
**[9:06:55]** large and they work exactly the same way  
**[9:06:58]** perfect so you can actually see how  
**[9:07:00]** useful this model is on very small  
**[9:07:02]** screens so if I Collapse my screen there  
**[9:07:04]** we go you can see how I control uh the  
**[9:07:06]** filters from there perfect uh so we  
**[9:07:09]** finished the category  
**[9:07:10]** screen uh great and what we have to do  
**[9:07:13]** now is we have to create the popup  
**[9:07:17]** model so in order to do that first we  
**[9:07:19]** have to create uh the store for that and  
**[9:07:22]** for that we're going to need a new  
**[9:07:24]** package so go ahead in your terminal and  
**[9:07:26]** I'm going to run npm install  
**[9:07:29]** two make sure you have the two stand  
**[9:07:31]** installed so just wait a couple of  
**[9:07:33]** seconds and mpm uh mpm run Dev  
**[9:07:37]** again there we go refresh your page to  
**[9:07:39]** ensure that it's working and go in the  
**[9:07:41]** root of your page and just go ahead and  
**[9:07:43]** create a new folder called Hooks and  
**[9:07:46]** inside you're going to go ahead and  
**[9:07:47]** create use- preview DM model. DS go  
**[9:07:52]** ahead and import  
**[9:07:54]** create from  
**[9:07:56]** suent like that and go ahead and  
**[9:08:00]** import product from types so I'm going  
**[9:08:03]** to separate this to great now let's  
**[9:08:06]** create the interface preview model store  
**[9:08:09]** let's add the is open to be Boolean  
**[9:08:12]** let's add the data to be an optional  
**[9:08:14]** product so it's this type right  
**[9:08:18]** here on uh on open is going to need data  
**[9:08:22]** which is a type of product and it's  
**[9:08:24]** going to be a void on close is just  
**[9:08:27]** going to be a void like that great now  
**[9:08:30]** write con use preview model to be create  
**[9:08:33]** which you just imported we're going to  
**[9:08:35]** use the type of preview model store go  
**[9:08:38]** ahead and open parenthesis open  
**[9:08:39]** parenthesis again and go ahead and  
**[9:08:41]** return an arrow function which returns  
**[9:08:43]** an immediate object it assigns the E  
**[9:08:45]** open to false the data by default is  
**[9:08:48]** going to be  
**[9:08:49]** undefined on open is going to use the  
**[9:08:52]** data which is a type of product and it's  
**[9:08:54]** going to use the set function to assign  
**[9:08:57]** data to uh that data and set the is open  
**[9:09:00]** to True like that and on close it's  
**[9:09:04]** going to be an arrow function which uses  
**[9:09:05]** the set and is uses is open to false  
**[9:09:08]** like that if you want to you can use a  
**[9:09:10]** shorthand for data like this there we go  
**[9:09:13]** so now we have to export default use  
**[9:09:16]** preview model like that perfect now  
**[9:09:19]** we're going to go ahead and create the  
**[9:09:20]** actual  
**[9:09:21]** model so let's go inside of our  
**[9:09:25]** components inside of UI and create a new  
**[9:09:28]** file model. PSX mark it as use client  
**[9:09:32]** and go ahead and create an interface  
**[9:09:34]** model props it's going to take open  
**[9:09:36]** which is a Boolean it's going to Tye on  
**[9:09:39]** close which is a  
**[9:09:42]** void and children which is react. react  
**[9:09:46]** node like this great now write const  
**[9:09:49]** model to be equal to react at FC model  
**[9:09:52]** props like that and we're going to go  
**[9:09:55]** ahead and just destruct this right here  
**[9:09:59]** so we're going to take in uh the  
**[9:10:03]** open on close and  
**[9:10:06]** children there we go now inside go ahead  
**[9:10:09]** and return we're going to create a  
**[9:10:11]** transition for this model so go ahead  
**[9:10:13]** and add  
**[9:10:15]** transition from headless UI react like  
**[9:10:18]** this show is going to be controlled by  
**[9:10:22]** open like like that appear here and as  
**[9:10:25]** fragment which you can import from react  
**[9:10:28]** so make sure you have fragment and  
**[9:10:29]** transition right here go ahead and open  
**[9:10:32]** the dialogue again from headless UI  
**[9:10:34]** react give it an as prop to be div class  
**[9:10:38]** name is going to be relative  
**[9:10:42]** z-10 and on close is going to be on  
**[9:10:47]** close great now inside of that open a  
**[9:10:50]** new div uh it's going to be a self  
**[9:10:52]** closing div so this div is going to  
**[9:10:54]** create our background  
**[9:10:56]** Shadow and so fixed ins set- Z BG Das  
**[9:11:00]** black and BG opacity -50 like  
**[9:11:03]** that so go ahead and create a new div  
**[9:11:06]** with a class name fixed inset d0  
**[9:11:09]** overflow dy- AO like that and inside  
**[9:11:12]** create  
**[9:11:14]** ative uh so just go ahead and point to  
**[9:11:17]** this div with a class name of Plex mean-  
**[9:11:21]** h- full items D Center justify Das  
**[9:11:24]** Center p-4 and  
**[9:11:28]** text- Center like  
**[9:11:33]** that inside of this div you're going to  
**[9:11:35]** go ahead and add a transition child so  
**[9:11:38]** transition. child like this and let's go  
**[9:11:42]** ahead and give it some props so as  
**[9:11:45]** fragment enter is going to be e- out  
**[9:11:49]** duration  
**[9:11:50]** D300 enter from is going to be opacity  
**[9:11:54]** d0 scale D  
**[9:11:57]** 95 enter two is going to be opacity d00  
**[9:12:02]** scale-1  
**[9:12:03]** 100 leave is going to be e- in duration  
**[9:12:09]** -200 leave from is going to be opacity  
**[9:12:13]** D1 100 and scale of  
**[9:12:16]** 100 and leave  
**[9:12:19]** two is going to be opacity D zero and  
**[9:12:22]** scale Dash 95 like that and now inside  
**[9:12:25]** we're going to create a dialog  
**[9:12:28]** panel so go ahead and write dialog.  
**[9:12:31]** panel like that let's go ahead and give  
**[9:12:34]** this dialog panel a class name so this  
**[9:12:37]** dialog panel is going to have a class  
**[9:12:38]** name of w- full Max dw-3 Exel overflow D  
**[9:12:44]** hidden rounded  
**[9:12:47]** dlg text- left and align Das middle  
**[9:12:52]** great  
**[9:12:53]** and inside of this dialogue panel we're  
**[9:12:55]** just going to create a couple of more  
**[9:12:56]** divs and we're going to render our  
**[9:12:57]** children inside so go ahead and open a  
**[9:13:00]** div with a class name of relative Flex  
**[9:13:02]** w- full items Das Center  
**[9:13:05]** [Music]  
**[9:13:07]** overflow hidden BG D white like that  
**[9:13:12]** it's also going to have a px  
**[9:13:15]** D4  
**[9:13:17]** pb-8  
**[9:13:19]** pt-4 Shadow D2 Excel like that that  
**[9:13:24]** smx-6  
**[9:13:26]** SM  
**[9:13:29]** pt-8 and MD  
**[9:13:32]** p-6 and LG p-8 so these are a bunch of  
**[9:13:36]** variations which are going to make the  
**[9:13:37]** padding look better uh  
**[9:13:40]** great and now inside create another div  
**[9:13:43]** right here with class  
**[9:13:45]** name of absolute right das4 and top-4  
**[9:13:50]** and inside we're going to render our  
**[9:13:51]** icon button so you can go ahead and  
**[9:13:54]** import that from do/ icon button or  
**[9:13:56]** change it to the components UI version  
**[9:13:59]** and inside I'm going to add the on click  
**[9:14:01]** to be on close and it's going to have an  
**[9:14:04]** icon which is going to be X which you  
**[9:14:06]** can import from Lucid  
**[9:14:09]** react go ahead and self close that icon  
**[9:14:12]** here and give it a size of 15 like this  
**[9:14:18]** there we go so I'm just going to expand  
**[9:14:21]** this entire screen so you can see uh  
**[9:14:23]** better like this uh if you don't want to  
**[9:14:26]** write all of this you can just go into  
**[9:14:27]** my GitHub for the front end store and  
**[9:14:29]** copy the model component uh great and  
**[9:14:32]** now just outside of this div right here  
**[9:14:35]** which holds the icon button we're going  
**[9:14:37]** to render the children like that there  
**[9:14:39]** we go so that finishes our Global model  
**[9:14:41]** and now we're going to actually reuse it  
**[9:14:44]** uh to show the preview model and don't  
**[9:14:46]** forget to export default model at the  
**[9:14:47]** end so export default model like that  
**[9:14:51]** there we go  
**[9:14:53]** so now let's go ahead and let's go back  
**[9:14:55]** inside of our components and in here  
**[9:14:58]** create a new file preview Das model. DSX  
**[9:15:01]** so go ahead and name it preview model  
**[9:15:04]** like that and let's just mark this as  
**[9:15:07]** use client as well so use client like  
**[9:15:11]** that it's not going to have any props  
**[9:15:13]** but it is going to access the preview  
**[9:15:15]** model store so con preview model is  
**[9:15:17]** going to be used preview model which you  
**[9:15:19]** can import from the hooks and cons  
**[9:15:21]** product is going to be use preview model  
**[9:15:24]** State state. data like that perfect and  
**[9:15:29]** if there is no product so if the model  
**[9:15:32]** has not loaded any data in that case  
**[9:15:34]** there is nothing to show so we not going  
**[9:15:36]** to show the model at all great instead  
**[9:15:38]** of div we're going to use model from do  
**[9:15:40]** UI model or/ components UI model if  
**[9:15:43]** that's what you  
**[9:15:45]** prefer great and now let's go ahead and  
**[9:15:48]** add some props here so open is going to  
**[9:15:50]** be preview model that is open like that  
**[9:15:55]** and on close it's going to be preview  
**[9:15:57]** model. on close like that inside we're  
**[9:16:01]** going to render our children so go ahead  
**[9:16:03]** and give this a class name of grid  
**[9:16:07]** w-o like  
**[9:16:09]** this uh is going to have grid  
**[9:16:12]** ds-1 items Das start Gap D  
**[9:16:15]** X-6 gap  
**[9:16:17]** dy-8 on small devices grid is going to  
**[9:16:21]** be whoops  
**[9:16:23]** that calls that-2 LG Gap D  
**[9:16:26]** x-8 there we go so we have that ready  
**[9:16:30]** now let's go ahead and render the  
**[9:16:32]** gallery so class name is going to be SM  
**[9:16:34]** call- sp-4 LG call-  
**[9:16:38]** sp-5 and inside we're going to render  
**[9:16:40]** our Gallery which we already have so you  
**[9:16:42]** can use either do/ gallery or you can  
**[9:16:44]** change into SL components like this and  
**[9:16:47]** it accepts images so use images product.  
**[9:16:50]** images like this there we go outside of  
**[9:16:53]** this div create a new div with a class  
**[9:16:56]** name sm- span  
**[9:16:59]** d8  
**[9:17:01]** lg- span  
**[9:17:04]** das7 and inside just render the info not  
**[9:17:07]** from Lucid but from doino it's the  
**[9:17:10]** component we created so either SL  
**[9:17:12]** components or  
**[9:17:14]** doino like that and give this a data of  
**[9:17:19]** product uh great perfect  
**[9:17:22]** now we have to create our model provider  
**[9:17:25]** so let's go ahead and close everything  
**[9:17:26]** here I'm going to go and create a  
**[9:17:28]** completely new folder here called  
**[9:17:30]** providers and inside create a new file  
**[9:17:33]** model- provider.  
**[9:17:36]** TSX model provider like that and what  
**[9:17:40]** I'm going to do is I'm just going to  
**[9:17:42]** open a fragment and inside I'm going to  
**[9:17:44]** render the preview model from at/  
**[9:17:46]** components preview model we're going to  
**[9:17:47]** mark this component as use client like  
**[9:17:51]** that and let's go ahead and do is  
**[9:17:53]** mounted trick so is mounted set is  
**[9:17:55]** mounted from use state which by default  
**[9:17:58]** is false I'm going to separate this  
**[9:18:00]** Imports use effect make sure you import  
**[9:18:04]** that from react and don't forget the  
**[9:18:06]** empty array right here set is mounted is  
**[9:18:08]** going to be true and if we are not  
**[9:18:11]** mounted in that case we're not going to  
**[9:18:13]** render the models because they can cause  
**[9:18:15]** problems with hydration perfect and now  
**[9:18:17]** that we have this we have to add that to  
**[9:18:20]** our Global layout so let's go ahead  
**[9:18:22]** inside app folder inside layout. TSX and  
**[9:18:25]** just above the navbar lad model Provider  
**[9:18:28]** from at/ providers model provider  
**[9:18:32]** perfect and now we are ready to use the  
**[9:18:33]** hook that you created to trigger models  
**[9:18:35]** from various places so let's go ahead  
**[9:18:38]** and let's find our uh product card so if  
**[9:18:42]** for me it's inside UI product card right  
**[9:18:44]** here so that component is this  
**[9:18:46]** individual component which renders these  
**[9:18:48]** buttons uh for cart and for this button  
**[9:18:51]** which we're going to use right now uh to  
**[9:18:53]** enlarge the screen great so go inside of  
**[9:18:56]** here right uh and go ahead and find the  
**[9:18:59]** icon button for expand and what you're  
**[9:19:02]** going to do here is you're going to uh  
**[9:19:04]** add a custom function on preview like  
**[9:19:07]** that go ahead and write F on preview to  
**[9:19:11]** be mouse event handler like that which  
**[9:19:15]** you can import from react so just make  
**[9:19:16]** sure you've imported that I'm going to  
**[9:19:18]** move it along with navigation to the  
**[9:19:21]** top uh great it's going to take in the  
**[9:19:25]** HTML button element like  
**[9:19:28]** that so we're going to get the event and  
**[9:19:31]** then we can use event. stop propagation  
**[9:19:33]** like that and we're going to pass in  
**[9:19:36]** preview model which we don't have so  
**[9:19:38]** let's go ahead above the router and add  
**[9:19:40]** cons preview model to be use preview  
**[9:19:42]** model like that from add/ hooks use  
**[9:19:45]** preview model perfect and then in this  
**[9:19:48]** preview model I'm going to add dot on on  
**[9:19:51]** open data like that so this stop stop  
**[9:19:54]** propagation is going to over override  
**[9:19:58]** the fact that this main div has an  
**[9:20:00]** onclick right so let's go ahead and try  
**[9:20:03]** and see if maybe we did something wrong  
**[9:20:05]** so I'm going to click here and there we  
**[9:20:06]** go it works for me and I have the  
**[9:20:08]** gallery right here perfect let's try in  
**[9:20:11]** this other category so if I click here  
**[9:20:13]** there we go works as well beautiful if I  
**[9:20:16]** try from the store I'm pretty sure we're  
**[9:20:18]** going to get the exact same results so I  
**[9:20:20]** can look at this here and at this here  
**[9:20:23]** and I have my little Gallery here  
**[9:20:25]** perfect uh what we have to do now is the  
**[9:20:27]** card  
**[9:20:29]** functionality great so now we have to  
**[9:20:31]** create our card functionality I'm going  
**[9:20:33]** to go ahead and close everything here  
**[9:20:34]** and before we continue I'm going to  
**[9:20:36]** install a package called react hot toast  
**[9:20:38]** which is something we already have  
**[9:20:40]** inside the admin but we need it here as  
**[9:20:42]** well so npm install react D hot- toast  
**[9:20:45]** so look at this command make sure you  
**[9:20:46]** install that and just press enter wait a  
**[9:20:50]** couple of seconds and then you can go  
**[9:20:51]** and mpm run Dev  
**[9:20:53]** uh again refresh here and there we go  
**[9:20:56]** now we have to create a toast provider  
**[9:20:58]** so I'm going to go inside my providers  
**[9:20:59]** and create a new file to-  
**[9:21:02]** provider. PSX let's go ahead and call  
**[9:21:05]** this toast provider like that and it's  
**[9:21:08]** going to be a client component like this  
**[9:21:11]** and all it's going to return is the  
**[9:21:16]** oops toaster from react hot toast like  
**[9:21:20]** that there we go that's all we need for  
**[9:21:21]** that and we have to add that to our app  
**[9:21:24]** layout. DSX So Below model provider add  
**[9:21:27]** the  
**[9:21:29]** toast toast Provider from as/ components  
**[9:21:32]** toast provider great so now we have to  
**[9:21:35]** create the store for our cart go ahead  
**[9:21:38]** inside Hooks and create a new file  
**[9:21:40]** actually you can just copy this file so  
**[9:21:42]** go ahead and copy this file and name it  
**[9:21:44]** use-  
**[9:21:45]** card go ahead and rename this from  
**[9:21:48]** preview model store to uh use cart like  
**[9:21:52]** this so we have the card store and the  
**[9:21:55]** use card use card use card perfect now  
**[9:21:57]** let's go ahead and modify the interface  
**[9:21:59]** a little bit so I'm going to go ahead  
**[9:22:01]** and add the items which are going to be  
**[9:22:02]** a type of  
**[9:22:03]** product we already have that import  
**[9:22:06]** right here add item is going to get the  
**[9:22:10]** individual product and work with that uh  
**[9:22:14]** remove item is going to work with an ID  
**[9:22:17]** of the product and it's going to work  
**[9:22:19]** with that and remove all is going to  
**[9:22:22]** will just be an empty void which is  
**[9:22:24]** going to obviously remove everything  
**[9:22:25]** from the cart so let's go ahead and  
**[9:22:28]** remove everything here uh and basically  
**[9:22:30]** what I want to do now is I'm going to  
**[9:22:32]** modify this a little bit so I'm going to  
**[9:22:34]** completely remove this create and just  
**[9:22:36]** leave create like this and what I want  
**[9:22:39]** to do is I want to import two more  
**[9:22:41]** packages so we have them don't worry uh  
**[9:22:44]** we're we're going to import persist and  
**[9:22:47]** create Json storage like this from SU SL  
**[9:22:53]** middleware like that so we're going to  
**[9:22:55]** create a store which is going to be uh  
**[9:22:57]** persisted in local storage so go ahead  
**[9:23:00]** and open create open persist like that  
**[9:23:02]** and give persist a pointy brackets and a  
**[9:23:04]** value of card store go ahead and open  
**[9:23:07]** brackets go ahead and extract the set  
**[9:23:10]** and get function open an arrow function  
**[9:23:12]** and return an immediate object so first  
**[9:23:15]** the items are going to be an empty array  
**[9:23:18]** like this uh let me just confirm that I  
**[9:23:21]** did this correctly just a second yep  
**[9:23:23]** everything is fine uh great so items are  
**[9:23:26]** default Mt then we have an item add item  
**[9:23:30]** which has the data which is a type of  
**[9:23:32]** product so make sure you have that we do  
**[9:23:35]** uh great so add item is going to work in  
**[9:23:38]** a way that we're going to get the  
**[9:23:39]** current items using con current  
**[9:23:44]** items uh get. items like that then we're  
**[9:23:48]** going to have the existing item con  
**[9:23:50]** existing item is going to be current  
**[9:23:52]** items. find item item. id identical to  
**[9:23:57]** data. ID like that if there is an  
**[9:24:01]** existing item in that case so if a user  
**[9:24:03]** tries to add an item which is already in  
**[9:24:06]** their card we're going to return a toast  
**[9:24:08]** from react hot toast so make sure you  
**[9:24:09]** import that and we're going to tell them  
**[9:24:12]** that so item already in  
**[9:24:15]** part great and if that's not the case  
**[9:24:18]** we're going to call the set function  
**[9:24:19]** we're going to call the object and write  
**[9:24:21]** items  
**[9:24:23]** which is an array we're going to spread  
**[9:24:25]** the current items and add the new one in  
**[9:24:27]** a form of data like that and toast.  
**[9:24:30]** success item added to  
**[9:24:35]** card great uh alongside add item we're  
**[9:24:38]** also going to have remove item so let's  
**[9:24:41]** go ahead and use the ID which is a type  
**[9:24:42]** of string open this function and go  
**[9:24:45]** ahead and call the set items open an  
**[9:24:48]** array  
**[9:24:49]** inside spread the get. items do filter  
**[9:24:53]** like that get the individual item and  
**[9:24:55]** filter by item. ID which is not  
**[9:24:57]** identical to this ID which we are  
**[9:24:59]** checking great and toast.  
**[9:25:04]** success item removed from the card like  
**[9:25:08]** that and the last function is remove  
**[9:25:11]** all so go ahead and just call set items  
**[9:25:15]** empty array like this great and now we  
**[9:25:19]** have to add a second parameter to this  
**[9:25:22]** uh persist uh uh function so let's go  
**[9:25:25]** ahead so find the last parenthesis here  
**[9:25:27]** and before that add a comma like this  
**[9:25:30]** and open an array and inside name card-  
**[9:25:35]** storage and storage is going to be  
**[9:25:39]** create Json storage go ahead and open an  
**[9:25:42]** arrow function and just write local  
**[9:25:44]** storage like this so you cannot import  
**[9:25:46]** that local storage is global like that  
**[9:25:50]** uh there we go so you can pause the  
**[9:25:51]** screen if the vly red lines were a  
**[9:25:53]** problem or you can go to my repository  
**[9:25:55]** and copy the working one perfect so now  
**[9:25:58]** we can use this card to add items to it  
**[9:26:01]** and we get a nice toast message and we  
**[9:26:03]** can check the count and we can render  
**[9:26:05]** them perfect let's go ahead and do that  
**[9:26:07]** now so let's go inside our Novar actions  
**[9:26:11]** so in the components Novar actions right  
**[9:26:13]** here uh go ahead and add the cart so  
**[9:26:17]** const cart is equal use  
**[9:26:19]** cart you can import that from as/ Hook  
**[9:26:22]** use cart and instead of rendering just  
**[9:26:25]** zero right here we're going to go ahead  
**[9:26:27]** and render cart. items. length so now  
**[9:26:31]** there going to stay zero but we're going  
**[9:26:32]** to change that soon so let's go back  
**[9:26:34]** into our product card so the place where  
**[9:26:37]** we added uh the preview model right now  
**[9:26:40]** so this thing now let's go ahead and add  
**[9:26:43]** the let's go ahead and add the uh add to  
**[9:26:47]** card functionality so I'm going to go uh  
**[9:26:49]** back here and I'm going to add I'm going  
**[9:26:51]** to find this shopping cart and I'm going  
**[9:26:53]** to uh give this on click a new function  
**[9:26:56]** called uh on add to cart and we're going  
**[9:27:00]** to go ahead and develop that now so  
**[9:27:03]** const you can actually copy this entire  
**[9:27:05]** thing so copy the on preview and rename  
**[9:27:08]** it on ADD to cart like that and instead  
**[9:27:11]** of using the preview model we're going  
**[9:27:13]** to go ahead and use the const cart equal  
**[9:27:15]** use cart and make sure you added the  
**[9:27:18]** import from ad hook sluse card great and  
**[9:27:20]** now that we have the card we can just  
**[9:27:22]** change this in the on add to cart  
**[9:27:24]** function to call the cart uh and it's  
**[9:27:28]** going to add item data and make sure you  
**[9:27:30]** use this on add to card so my T is  
**[9:27:33]** lowercase my mistake so on add to card  
**[9:27:35]** like this there we go so let's see what  
**[9:27:37]** happens now I'm going to refresh this  
**[9:27:40]** and I'm going to click here and there we  
**[9:27:42]** go item added to card and you can see  
**[9:27:43]** there's a number one here if I try again  
**[9:27:45]** it says item is already in card if I try  
**[9:27:48]** on another one now I have two items in  
**[9:27:50]** card and even if I refresh my page it's  
**[9:27:52]** persisted great that's exactly what we  
**[9:27:54]** want so now we have to create the cart  
**[9:27:57]** view so for that we're going to go back  
**[9:28:00]** inside of our navbar actions right here  
**[9:28:02]** and let's go ahead and let's add the  
**[9:28:03]** router here so const router is equal use  
**[9:28:06]** router from next SL navigation like that  
**[9:28:09]** so just make sure you add  
**[9:28:11]** that uh great and on this button right  
**[9:28:14]** here I'm going to add an on click which  
**[9:28:17]** is going to be an arrow function which  
**[9:28:18]** is going to called the router. push to/  
**[9:28:21]** cart like  
**[9:28:23]** that and if you go ahead and try you're  
**[9:28:27]** going to get a 404 because SL card does  
**[9:28:29]** not exist so that's what we're going to  
**[9:28:32]** do now we're going to go ahead uh and  
**[9:28:34]** create our card page so let's go ahead  
**[9:28:36]** I'm going to close everything here I'm  
**[9:28:38]** going into the app folder routes and I'm  
**[9:28:40]** creating a new folder cart and inside  
**[9:28:42]** I'm going to create a file page.  
**[9:28:44]** DSX card page div card page like that  
**[9:28:50]** and if I refresh right now there we go  
**[9:28:51]** it says card page let's go ahead let's  
**[9:28:54]** mark this as use client like that uh and  
**[9:28:58]** let's do do the good old mounting tricks  
**[9:29:00]** so const is mounted set is mounted to be  
**[9:29:05]** use State  
**[9:29:07]** false use  
**[9:29:09]** effect go  
**[9:29:12]** ahead and you already know what to do so  
**[9:29:15]** set is mounted it's going to be false  
**[9:29:16]** here like that and give it a default  
**[9:29:20]** value if it's not mounted  
**[9:29:23]** in that case return null perfect and now  
**[9:29:28]** let's go ahead and develop so give it a  
**[9:29:30]** class name of B- white like that and  
**[9:29:34]** let's go and add the container from at/  
**[9:29:37]** components UI container so I'm just  
**[9:29:39]** going to separate these two inputs  
**[9:29:41]** perfect and let's go inside and let's  
**[9:29:44]** render a div with the class name of p  
**[9:29:46]** x-4 p  
**[9:29:49]** y-16 SM px-6  
**[9:29:52]** LG  
**[9:29:54]** px-8 like that inside open an H1 element  
**[9:29:58]** and write shopping cart like that and  
**[9:30:01]** let's go ahead uh and let's give this a  
**[9:30:04]** class  
**[9:30:06]** name uh let me just refresh this  
**[9:30:10]** uh I'm trying to figure out why nothing  
**[9:30:13]** is  
**[9:30:15]** showing uh uh let me just see if iand  
**[9:30:19]** I'm wondering if it's because of uh the  
**[9:30:23]** mounting huh let's change this to Black  
**[9:30:26]** see what's going on uh okay let me just  
**[9:30:28]** spend uh just a little bit debugging why  
**[9:30:31]** this is  
**[9:30:32]** happening all right so for now let's  
**[9:30:34]** continue developing but I'm not going to  
**[9:30:36]** use this is mounted looks like there is  
**[9:30:37]** a problem with it uh in the version that  
**[9:30:39]** I worked with this was fine but right  
**[9:30:41]** now seems to be a problem nevertheless  
**[9:30:44]** uh let's go ahead uh and let's add the  
**[9:30:46]** card so const card is going to be used  
**[9:30:49]** card from hooks used card like this  
**[9:30:53]** great and now let's go ahead and  
**[9:30:55]** continue here so change this back to BG  
**[9:30:57]** white like that now we have the shopping  
**[9:30:59]** cart here let's give this a class name  
**[9:31:01]** of tt-3 XL f-bold and text- black like  
**[9:31:05]** that beautiful and just below this  
**[9:31:08]** heading we're going to open a new div  
**[9:31:10]** and let's go ahead and write class name  
**[9:31:12]** here mt-12 LG  
**[9:31:16]** grid LG grid ds-12 LG items Das start  
**[9:31:21]** Gap  
**[9:31:22]** x-12 like this so inside of this uh  
**[9:31:27]** inside of this grid right here so I just  
**[9:31:28]** collapse so you can see uh we're going  
**[9:31:30]** to go ahead and open a new div with the  
**[9:31:32]** class name of LG call- span  
**[9:31:37]** D7 and that's going to be um so we're  
**[9:31:41]** going to iterate our card items here or  
**[9:31:43]** we're going to show the result that  
**[9:31:44]** there is there there are no card items  
**[9:31:46]** so card. items. length zero in that case  
**[9:31:49]** I'm going to show a paragra which is  
**[9:31:52]** going to say no items added to  
**[9:31:55]** cart great and let's also give that a  
**[9:31:58]** class name of text-  
**[9:32:01]** neutral 500 great uh so that's one case  
**[9:32:06]** other than that we're going to open a u  
**[9:32:08]** so unordered list and inside I'm going  
**[9:32:10]** to write card. items. map item like that  
**[9:32:14]** I'm going to go ahead and add the card  
**[9:32:15]** item component which does not exist yet  
**[9:32:17]** but we're going to create it and I'm  
**[9:32:19]** going to ahead and give it a key of  
**[9:32:21]** item. ID and data of item like this  
**[9:32:25]** great so let's create the card item  
**[9:32:26]** component so I'm going to go uh inside  
**[9:32:29]** the components right here create a new  
**[9:32:31]** folder  
**[9:32:33]** components like that and inside I'm  
**[9:32:35]** going to create a new item called card-  
**[9:32:37]** item. vsx like that uh let's go ahead  
**[9:32:40]** and let's import image from next SL  
**[9:32:44]** image like that let's import toast from  
**[9:32:47]** react hot toast let's import X from BL  
**[9:32:52]** react like that and I'm also going to  
**[9:32:54]** mark this entire thing as client so use  
**[9:32:57]** client like that let's go ahead and  
**[9:33:00]** import icon button from components UI  
**[9:33:02]** icon button let's import the currency  
**[9:33:05]** from components UI currency let's import  
**[9:33:07]** use card from hooks use card and let's  
**[9:33:10]** import the product type from types like  
**[9:33:13]** that great the interface for card item  
**[9:33:16]** props is going to be data which is a  
**[9:33:18]** type of product and let's go ahead and  
**[9:33:21]** write card item here and for now I'm  
**[9:33:24]** just going to write a div card item like  
**[9:33:27]** that and let's just assign react. FC  
**[9:33:29]** cart item props and structure the data  
**[9:33:33]** and now we can go back inside our page.  
**[9:33:35]** DSX and I can use this card item right  
**[9:33:38]** here so import card item from SL  
**[9:33:41]** components uh SL card item like that  
**[9:33:45]** perfect and you can see we have some  
**[9:33:47]** hydration errors so that's what I was  
**[9:33:48]** trying to fix with the uh with the uh is  
**[9:33:52]** mounted but don't worry I'm going to get  
**[9:33:54]** to that later I just want to finish the  
**[9:33:55]** UI first uh great so we have this card  
**[9:33:58]** item right here let's go ahead and  
**[9:33:59]** create the UI for it first so uh instead  
**[9:34:02]** of div it's going to be a list item and  
**[9:34:05]** let's give this a class name of flex py-  
**[9:34:07]** 6 and Border dasb like that and inside  
**[9:34:11]** I'm going to create a div with a class  
**[9:34:14]** name uh of relative H-24 w-20 24 like  
**[9:34:19]** that rounded D MD over fl-  
**[9:34:23]** hidden uh  
**[9:34:25]** SM  
**[9:34:27]** h-48 and  
**[9:34:29]** SM w- 48 as well great and inside I'm  
**[9:34:34]** going to use the image component which I  
**[9:34:36]** imported from next above uh it's going  
**[9:34:38]** to have the Field property and it's  
**[9:34:40]** going to have the source which is data.  
**[9:34:42]** images the first one. URL like that  
**[9:34:46]** there we go so I have two items in my  
**[9:34:47]** card now and the alt is going to be  
**[9:34:50]** empty and class name is going to object  
**[9:34:52]** D cover object D Center like this there  
**[9:34:55]** we go beautiful and outside of this div  
**[9:34:58]** go ahead and create a new one with the  
**[9:34:59]** class name of relative ml D4 Flex Flex  
**[9:35:03]** D1 Flex D call and justify D  
**[9:35:08]** between smml D6 like that all right now  
**[9:35:14]** inside I'm going to open a new div the  
**[9:35:17]** class name of absolute z-10 write- Z and  
**[9:35:21]** top- z and that is going to be the  
**[9:35:24]** button to remove it so icon button which  
**[9:35:26]** we already have imported and on click is  
**[9:35:30]** going to be for now empty and we're  
**[9:35:33]** going to go ahead and give it an icon of  
**[9:35:34]** X which we have imported from lucid and  
**[9:35:37]** size of 15 like this there we go so now  
**[9:35:39]** you can see how we have uh you can see  
**[9:35:42]** how it takes full screen on mobile but  
**[9:35:44]** on desktop it just takes half the screen  
**[9:35:45]** because this is where we're going to  
**[9:35:46]** have our summary uh great so we have  
**[9:35:50]** that icon button now let's go head and  
**[9:35:52]** outside of this div create a new div  
**[9:35:54]** right here with a class  
**[9:35:58]** name of relative pr-9 SM grid SM grid  
**[9:36:04]** d-2 SM Gap  
**[9:36:07]** dx- uh 6 and S smpr d0 like that and  
**[9:36:13]** inside I'm going to go ahead and create  
**[9:36:15]** a class name relative sorry Flex justify  
**[9:36:20]** Dash between  
**[9:36:22]** like  
**[9:36:23]** that and I'm going to create a paragraph  
**[9:36:25]** with the class name of text- LG font  
**[9:36:29]** semi bold and text- black and inside I'm  
**[9:36:32]** going to render data. name like that so  
**[9:36:35]** it says random shirt and navy suit here  
**[9:36:38]** perfect outside of this paragraph and  
**[9:36:41]** outside of this div I'm going to go  
**[9:36:42]** ahead and open another div with the  
**[9:36:43]** class name of mt-1 flex and text  
**[9:36:48]** DSM like that and inside I'm going to  
**[9:36:51]** open up paragraph which is going to  
**[9:36:52]** render data. color. name like that and  
**[9:36:56]** let's give this a class name of text-  
**[9:36:59]** gray- 500 like that perfect and I'm  
**[9:37:03]** going to copy this and use data. size.  
**[9:37:06]** name for this one and I'm going to add a  
**[9:37:08]** class name to the second one which is  
**[9:37:10]** going to be uh ml D4 and Border DL and  
**[9:37:14]** Border d  
**[9:37:15]** gr-200 uh  
**[9:37:17]** pl-4 as well and we already have the  
**[9:37:20]** text Gray there we go so now we have the  
**[9:37:22]** black and medium uh right here perfect  
**[9:37:25]** and outside of this div our final  
**[9:37:27]** component is the currency which we  
**[9:37:29]** already have imported and the value is  
**[9:37:31]** going to be data. price like this there  
**[9:37:34]** we go so you can see how it looks on  
**[9:37:35]** desktop and you can see how it looks on  
**[9:37:38]** mobile perfect great now let's go ahead  
**[9:37:41]** and let's create uh our summary  
**[9:37:43]** component actually before we do that  
**[9:37:45]** let's enable the ability to remove a  
**[9:37:47]** product so go ahead here and add const  
**[9:37:50]** card to be use card which we already  
**[9:37:54]** have imported like this and const on  
**[9:37:58]** remove go ahead and write card. remove  
**[9:38:01]** item data. id like that and use this on  
**[9:38:05]** remove instead of this icon button on  
**[9:38:07]** click right here perfect so I'm going to  
**[9:38:09]** go ahead and try now if I click here  
**[9:38:11]** there we go item remove from the card  
**[9:38:13]** meaning that I can go ahead and try and  
**[9:38:15]** add it again so I'm going to go to the  
**[9:38:16]** store there we go I can add it back  
**[9:38:19]** again perfect now let's add the summary  
**[9:38:22]** part so let's go back uh inside of our  
**[9:38:26]** page. DSX for the card right here I'm  
**[9:38:30]** going to close everything here and go  
**[9:38:33]** ahead uh and find the end of the  
**[9:38:35]** unordered list and find the end of this  
**[9:38:37]** div right here and in here we're going  
**[9:38:39]** to add the summary which right now  
**[9:38:41]** doesn't exist so it's just going to  
**[9:38:43]** throw an error so let's go inside of our  
**[9:38:45]** components and create a new file  
**[9:38:46]** summary. DSX great now inside go ahead  
**[9:38:50]** and Mark this as you client go ahead uh  
**[9:38:53]** and we have to install one package  
**[9:38:54]** called axus so let's go ahead and close  
**[9:38:57]** this and run mpm install axus so look at  
**[9:39:00]** this command and make sure you install  
**[9:39:02]** that wait a couple of seconds and then  
**[9:39:04]** I'm going to go ahead and mpm run Dev my  
**[9:39:07]** project again and refresh this so import  
**[9:39:10]** axus from axus like that import uh use  
**[9:39:15]** effect from react like that and import  
**[9:39:19]** use search params from next SL  
**[9:39:22]** navigation let's go ahead and import the  
**[9:39:25]** button from components UI button like  
**[9:39:27]** that and import the currency from add  
**[9:39:30]** components UI currency import use card  
**[9:39:33]** from ad hooks use card and import the  
**[9:39:37]** toast from react hot toast and you can  
**[9:39:39]** move that uh here perfect so con summary  
**[9:39:43]** is not going to have any props so you  
**[9:39:45]** can just go ahead and start developing  
**[9:39:47]** the component immediately and remember  
**[9:39:49]** to export default summary  
**[9:39:53]** like this and I'm just going to return a  
**[9:39:56]** div which is going to say summary so I  
**[9:39:58]** can go back in my page DSX and import  
**[9:40:00]** that the same way I did with card item  
**[9:40:02]** so instead of card item it's going to be  
**[9:40:03]** summary and I'm going to change the path  
**[9:40:06]** to summary like this there we go so yes  
**[9:40:10]** we're still getting these hydration  
**[9:40:12]** errors I'll I'll address that uh later  
**[9:40:14]** so if you want you can either develop in  
**[9:40:15]** Mobile mode or in desktop mode it's it's  
**[9:40:17]** going to be the same uh now in summary  
**[9:40:20]** let's go ahead  
**[9:40:22]** and let's create the interface first so  
**[9:40:24]** let's go ahead and write the class name  
**[9:40:27]** here so it's going to be empty 16  
**[9:40:30]** rounded - LG bg-- 50 PX -4 P  
**[9:40:35]** y-6  
**[9:40:38]** sn-6 LG co- sp-5 LG mt- Z  
**[9:40:45]** lgp  
**[9:40:47]** b-8 like that okay now that we have that  
**[9:40:51]** in side I'm going to add an H2 element  
**[9:40:53]** which is going to say order summary like  
**[9:40:56]** this and I'm going to give this a class  
**[9:40:58]** name of text- LG font D medium uh and  
**[9:41:03]** text- gray- 900 like that perfect and  
**[9:41:08]** inside let's open a div right here with  
**[9:41:11]** a class  
**[9:41:13]** name uh the class name is going to be  
**[9:41:15]** empty -6 and space-  
**[9:41:18]** y-4 like that and inside open a d with  
**[9:41:21]** the class  
**[9:41:22]** name uh Flex items D Center  
**[9:41:27]** justify Das between uh border  
**[9:41:32]** DT border DT and Border D gray-20 and  
**[9:41:38]** pt-4 like that uh great now inside I'm  
**[9:41:43]** going to go ahead and add a new  
**[9:41:45]** div and this div is going to have the  
**[9:41:48]** order total Tex and a class name of  
**[9:41:53]** text-base font D medium text- grade- 900  
**[9:41:59]** like that great and just after that I'm  
**[9:42:02]** going to add the currency which I have  
**[9:42:03]** imported and give it a value of uh well  
**[9:42:06]** for now we can uh you can just write  
**[9:42:09]** whatever you want for example 45 and you  
**[9:42:10]** can see how it formats it dollars right  
**[9:42:12]** here uh great now outside of both of  
**[9:42:16]** these divs right here so just on the  
**[9:42:18]** last one add the button  
**[9:42:23]** and say  
**[9:42:25]** checkout there we go uh all right and  
**[9:42:28]** let's go ahead and give this a class  
**[9:42:30]** name of w- and mt-6 like this there we  
**[9:42:34]** go now it looks much better now let's go  
**[9:42:36]** ahead and create the actual calculations  
**[9:42:38]** for the total price so I'm going to go  
**[9:42:41]** ahead and get the card so con card is  
**[9:42:43]** equal to use card like that and let's go  
**[9:42:46]** ahead and get the items uh yeah so  
**[9:42:48]** actually we didn't have to use it like  
**[9:42:50]** this so const item items is equal to use  
**[9:42:52]** card get the state and write state.  
**[9:42:55]** items like that there we go uh and get  
**[9:42:59]** the remove all options con remove all  
**[9:43:02]** from use card State state. remove all so  
**[9:43:06]** I'm extracting it like this because I'm  
**[9:43:07]** going to use it inside use effects uh  
**[9:43:10]** and also let's get search params so cons  
**[9:43:12]** search perams use search params like  
**[9:43:16]** that perfect now let's go ahead and  
**[9:43:19]** let's calculate the total price so con  
**[9:43:21]** total price is equal to items.  
**[9:43:25]** reduce total and item like this and just  
**[9:43:29]** return total plus number and item. price  
**[9:43:34]** like  
**[9:43:35]** this uh and default value is going to be  
**[9:43:38]** zero like that there we go and now we  
**[9:43:40]** can use the total price instead of this  
**[9:43:42]** hardcoded 45 right here there we go so  
**[9:43:44]** now it combined the prices of the navy  
**[9:43:45]** suit and the random shirt and if I  
**[9:43:47]** remove the navy suit you can see how  
**[9:43:49]** it's just the random shirt  
**[9:43:51]** perfect now let's go ahead and let's add  
**[9:43:54]** the on checkout button uh on checkout  
**[9:43:57]** function so const on  
**[9:44:00]** checkout is going to be as  
**[9:44:03]** synchronous and const response is going  
**[9:44:06]** to be await axus dopost open pointy  
**[9:44:11]** brackets and go inead and write process.  
**[9:44:16]** environment. nextt undoru _ API URL so  
**[9:44:20]** practic Bally what's in our environment  
**[9:44:22]** right here so we're going to connect to  
**[9:44:24]** our dashboard Now using this and go  
**[9:44:27]** outside SL checkout so this is an AP  
**[9:44:29]** route that we don't have yet but we're  
**[9:44:30]** going to have to create uh great and we  
**[9:44:33]** have to pass in the data the data is  
**[9:44:35]** going to be product IDs which is going  
**[9:44:36]** to be uh basically items. map  
**[9:44:40]** item item. id like that perfect and then  
**[9:44:44]** go ahead and do  
**[9:44:47]** window.location response. dat. URL like  
**[9:44:51]** that perfect and use this on checkout uh  
**[9:44:54]** for the on  
**[9:44:57]** click of this button right here perfect  
**[9:45:00]** and now I have to create uh the response  
**[9:45:04]** to this so after this checkout works  
**[9:45:06]** it's going to redirect us back to here  
**[9:45:08]** so we have to create a use  
**[9:45:11]** effect which is going to detect what  
**[9:45:14]** happens so let's go ahead and write if  
**[9:45:17]** search Rams doget  
**[9:45:22]** success in that case toast.  
**[9:45:25]** success payment completed like that and  
**[9:45:29]** we're going to call remove all to remove  
**[9:45:30]** all products from the store otherwise if  
**[9:45:32]** search  
**[9:45:35]** perams has a cancell  
**[9:45:38]** it  
**[9:45:40]** whoops in that case toast. error  
**[9:45:44]** something went wrong like that go ahead  
**[9:45:48]** and add search forams  
**[9:45:52]** uh and remove all to the dependency  
**[9:45:54]** array perfect so that finishes uh our  
**[9:45:58]** cart and if I'm if I'm not mistaken that  
**[9:46:00]** finishes our uh our entire uh store Page  
**[9:46:05]** right here so what we have to do now is  
**[9:46:07]** we have to create uh the actual  
**[9:46:09]** functionality web hook great let's go  
**[9:46:11]** ahead and do that  
**[9:46:14]** now so in order to continue and to  
**[9:46:17]** actually finish and wrap up our checkout  
**[9:46:19]** and everything inside here uh what we  
**[9:46:21]** have to do is create our stripe udal so  
**[9:46:24]** let's go ahead and I'm going to close  
**[9:46:26]** everything here and I'm going to go  
**[9:46:28]** inside my lid folder right here and I'm  
**[9:46:31]** going to go and create a not a new  
**[9:46:33]** folder but a new file called stripe. DS  
**[9:46:36]** like this and I have to install a new  
**[9:46:38]** package so temporarily I'm going to shut  
**[9:46:41]** down this app and write mpm install  
**[9:46:43]** stripe so make sure you do npm install  
**[9:46:46]** stripe and press enter and go ahead and  
**[9:46:48]** npm run Dev again so this one is going  
**[9:46:51]** to run on locol 3,000 because this one  
**[9:46:53]** is running on  
**[9:46:54]** 3001 uh great so let's go ahead and  
**[9:46:58]** import Stripe from stripe like this and  
**[9:47:01]** Export  
**[9:47:02]** const export con stripe is equal to new  
**[9:47:06]** stripe like this and what we have to  
**[9:47:09]** pass in now is the stripe API key so  
**[9:47:11]** let's go ahead and do that so either go  
**[9:47:13]** to stripe.com or Google it basically you  
**[9:47:16]** have to find a way to create an account  
**[9:47:18]** to for stripe uh I'm just going to go  
**[9:47:21]** ahead and sign  
**[9:47:24]** in and I'll be in my dashboard so I'll  
**[9:47:27]** just pause and load that screen there we  
**[9:47:29]** go so I'm inside my stripe account and  
**[9:47:31]** I'm going to create a new account and  
**[9:47:34]** I'm going to call this something like a  
**[9:47:35]** tutorial or something let's just wait a  
**[9:47:38]** second for this to load so it's going to  
**[9:47:39]** be called  
**[9:47:41]** e-commerce dadmin  
**[9:47:44]** dvideo and I'm going to click create an  
**[9:47:47]** account  
**[9:47:48]** here great so now we can go ahead uh and  
**[9:47:52]** here you have your publishable key and  
**[9:47:53]** your secret here so go ahead and copy  
**[9:47:55]** the secret key right here and basically  
**[9:47:59]** what we have to do is we have to add an  
**[9:48:01]** environment variable so let's go inside  
**[9:48:03]** our environment right here and just pass  
**[9:48:06]** stripe _ API strore key and pass in this  
**[9:48:11]** uh secret key right here so I copied it  
**[9:48:14]** from here secret key great so now that  
**[9:48:18]** we have the stripe API key we can go  
**[9:48:20]** back in now stripe. TS uh function right  
**[9:48:23]** here and inside you're going to write  
**[9:48:25]** process. environment. stripe API uncore  
**[9:48:29]** key and just put the question mark at  
**[9:48:30]** the end to fix the typescript error and  
**[9:48:33]** inside I'm going to use the API version  
**[9:48:35]** of  
**[9:48:36]** 20022 1115 and typescript is going to be  
**[9:48:41]** true like that perfect now that we have  
**[9:48:45]** the stripe we can go ahead and create  
**[9:48:47]** our checkout route so I'm going to close  
**[9:48:49]** everything here I'm going to go in  
**[9:48:50]** inside the app folder inside API inside  
**[9:48:53]** store ID and create a new folder called  
**[9:48:56]** checkout and then I'm going to go ahead  
**[9:48:58]** and create a new file called route. TS  
**[9:49:02]** right here great so go ahead and import  
**[9:49:04]** Stripe from  
**[9:49:06]** stripe and go ahead and import next  
**[9:49:10]** response from next SLS  
**[9:49:13]** server go ahead and import the stripe  
**[9:49:16]** library from the util like that and  
**[9:49:18]** import Prisma DB from as/ Prisma DB so  
**[9:49:23]** now I'm going to create a object course  
**[9:49:26]** headers because I'm going to reuse this  
**[9:49:29]** basically the post request is not going  
**[9:49:30]** to work right now uh in my uh front end  
**[9:49:34]** store because course is going to prevent  
**[9:49:36]** that because it's on a different origin  
**[9:49:38]** so this is on locol 3000 and this is on  
**[9:49:40]** locol 3001 so it's not going to work so  
**[9:49:43]** I'm going to create the headers access  
**[9:49:46]** Das  
**[9:49:47]** control- allow D origin like that  
**[9:49:51]** is going to be  
**[9:49:52]** asteris  
**[9:49:55]** access-control-allow-methods  
**[9:49:57]** is going to be get  
**[9:50:01]** comma post comma put comma delete comma  
**[9:50:06]** options  
**[9:50:09]** access-control-allow-headers is going to  
**[9:50:12]** be content Das type like that and  
**[9:50:16]** authorization like this great and for  
**[9:50:19]** self-control I'm just just going to copy  
**[9:50:21]** this from my source code there we go so  
**[9:50:23]** just make sure that it's correct now  
**[9:50:25]** let's go ahead and Export assing  
**[9:50:27]** function options like that and return  
**[9:50:31]** next response. Json first argument is  
**[9:50:36]** empty and in the second argument we're  
**[9:50:37]** going to use this headers course headers  
**[9:50:39]** so before we do the post request we have  
**[9:50:42]** to do the options request otherwise the  
**[9:50:43]** course is still not going to work and  
**[9:50:45]** now we can go ahead and create our post  
**[9:50:47]** request so export asking function post  
**[9:50:50]** it's going to ahead and take the request  
**[9:50:52]** which is request and it's going to have  
**[9:50:54]** the pams which take in the uh pams which  
**[9:50:58]** is an object which has the store ID  
**[9:51:01]** which is a type of string like that  
**[9:51:03]** great so go ahead and open this function  
**[9:51:05]** right here first let's check if we have  
**[9:51:08]** the uh product IDs so con product IDs  
**[9:51:12]** from await request. Json like that  
**[9:51:15]** because that is what we are sending in  
**[9:51:16]** the front end so this checkout as you  
**[9:51:18]** can see send the product IDs which are  
**[9:51:20]** in the cart so that's what we expect  
**[9:51:22]** right here great uh so what we have to  
**[9:51:25]** do now is check whether we have those so  
**[9:51:27]** if there are no product IDs or if  
**[9:51:29]** product id. length is equal to zero in  
**[9:51:33]** that case return new next  
**[9:51:35]** response product IDs are  
**[9:51:38]** required and just go ahead and create a  
**[9:51:42]** status of 400 like that great now go  
**[9:51:46]** ahead and write const products are equal  
**[9:51:48]** to await Prisma DB product. find  
**[9:51:52]** many where ID is in product IDs so we're  
**[9:51:57]** going to find all of those products  
**[9:51:59]** which have this products IDs sent right  
**[9:52:01]** here great now let's go ahead and create  
**[9:52:04]** a constant for line items which we're  
**[9:52:05]** going to send to stripe so const line  
**[9:52:08]** items is a type of stripe. checkout.  
**[9:52:11]** session create Rams doline item and give  
**[9:52:15]** it an array and the default value of an  
**[9:52:17]** empty array like this so I'm just going  
**[9:52:19]** to expand my screen a little bit as you  
**[9:52:20]** can see great now in here I'm going to  
**[9:52:23]** write products do for each  
**[9:52:26]** product I'm going to write line items.  
**[9:52:31]** push and inside what I'm going to do is  
**[9:52:35]** I'm going to add the quantity to be one  
**[9:52:38]** the price underscore data is going to be  
**[9:52:41]** currency which is US  
**[9:52:45]** Dollars like that and productor data  
**[9:52:49]** inside is going to be name product. name  
**[9:52:53]** like that and we're also going to have  
**[9:52:55]** the unitor amount which is going to have  
**[9:52:58]** product. price to number because uh it's  
**[9:53:01]** a decimal times 100 there we go uh  
**[9:53:06]** perfect so now we have that and now we  
**[9:53:08]** have to create our order so go ahead and  
**[9:53:11]** write  
**[9:53:11]** const order is equal to await Prisma db.  
**[9:53:15]** order.  
**[9:53:17]** create data we're going to pass in the  
**[9:53:20]** the store  
**[9:53:22]** ID from perams store ID like that is  
**[9:53:27]** paid by default is going to be set to  
**[9:53:29]** false because this is just the checkout  
**[9:53:31]** session and Order  
**[9:53:34]** items are going to be create product IDs  
**[9:53:38]** do map product ID which is a type of  
**[9:53:42]** string go ahead and return an immediate  
**[9:53:45]** object and write  
**[9:53:48]** product connect  
**[9:53:50]** ID product ID like that uh great and now  
**[9:53:56]** that we created our order using this  
**[9:53:58]** method we're going to go ahead and  
**[9:54:00]** create a session so cons session is  
**[9:54:03]** going to be await stripe. checkout.  
**[9:54:05]** sessions. create like that we're going  
**[9:54:09]** to pass in the line items which we have  
**[9:54:11]** created mode is going to be  
**[9:54:14]** payment billing address collection is  
**[9:54:16]** going to be required because we want to  
**[9:54:18]** receive the address from our customer  
**[9:54:21]** phone number collection is also going to  
**[9:54:23]** be  
**[9:54:24]** enabled and required now successor URL  
**[9:54:29]** for that we have to create a an  
**[9:54:31]** environment variable so go back in the  
**[9:54:33]** environment right here and go ahead and  
**[9:54:37]** add front  
**[9:54:40]** endore store URL and in my case that's  
**[9:54:44]** going to be locol 3001 so go ahead and  
**[9:54:47]** copy locol 3001 I'm pretty sure it's the  
**[9:54:49]** same for for you so you can just go  
**[9:54:51]** ahead and paste that here and make sure  
**[9:54:54]** to remove the back slash so make sure  
**[9:54:57]** it's like this great and now you're  
**[9:55:00]** going to use this so process.  
**[9:55:03]** environment. front endore store URL make  
**[9:55:07]** sure you didn't accidentally mistype  
**[9:55:09]** that so frontend store URL like that and  
**[9:55:12]** we're going to redirect back to slart  
**[9:55:14]** with a success one so when we go back  
**[9:55:18]** here this use effect is going to notice  
**[9:55:20]** that it was success and it's going to  
**[9:55:21]** trigger payment completed uh great and  
**[9:55:24]** we're going to have do the same thing  
**[9:55:26]** but we're going to have uh the cancel  
**[9:55:28]** URL and in this case we're going to do  
**[9:55:32]** canceled canceled one so then we're  
**[9:55:34]** going to show the error that something  
**[9:55:36]** went wrong uh great and let's also add  
**[9:55:38]** the  
**[9:55:39]** metadata order id order. id so we're  
**[9:55:42]** going to use the metadata after we add  
**[9:55:44]** our web hook so once the user has paid  
**[9:55:47]** we're going to load this exact session  
**[9:55:49]** use this metadata to find this order  
**[9:55:52]** which was created and we're going to  
**[9:55:53]** change the status to paid great and  
**[9:55:57]** return next response.  
**[9:56:00]** Json url session. url like that and go  
**[9:56:06]** ahead and write headers again course  
**[9:56:08]** headers this course thing is very  
**[9:56:10]** important don't try uh and avoid that uh  
**[9:56:14]** great so we have that now let's go ahead  
**[9:56:16]** and let's try and see if this is working  
**[9:56:19]** or if we are having some errors so I'm  
**[9:56:21]** going to go ahead and I'm going to  
**[9:56:23]** prepare my uh my network tab right  
**[9:56:27]** here uh just a second Network okay and  
**[9:56:31]** let's go ahead and try and click check  
**[9:56:32]** out to see what happens so it says  
**[9:56:35]** pending pending pending let's see if  
**[9:56:37]** it's going to redirect there we go I'm  
**[9:56:39]** redirected and I have a random shirt  
**[9:56:42]** right here of  
**[9:56:43]** $39 and that should have created uh an  
**[9:56:48]** order in my database if this works  
**[9:56:50]** correctly there's a chance we made a  
**[9:56:52]** mistake I don't know there we go we have  
**[9:56:54]** a random shirt order with a price of $39  
**[9:56:58]** and a status paid off false beautiful  
**[9:57:01]** all that's left to do is to create a web  
**[9:57:03]** hook so right now yeah this won't work  
**[9:57:06]** this is going to stay unpaid uh you can  
**[9:57:08]** see how I got the error something went  
**[9:57:09]** wrong because we got it cancelled and  
**[9:57:11]** this order is going to stay unpaid for  
**[9:57:13]** now but what we're going to do now is  
**[9:57:15]** create the web hook which is going to  
**[9:57:17]** actually uh notice when we pay something  
**[9:57:19]** so let's go ahead and do that now so  
**[9:57:22]** what we have to do is we have to connect  
**[9:57:24]** to a web hook locally because we are not  
**[9:57:25]** in production right now so go into  
**[9:57:27]** stripe and write web hooks in this big  
**[9:57:30]** search bar right  
**[9:57:35]** here and why is it not searching for  
**[9:57:38]** anything just a second let me find where  
**[9:57:40]** it  
**[9:57:41]** is uh all right so I don't know why it's  
**[9:57:44]** not showing up in my search but all you  
**[9:57:45]** have to do is click on the developers  
**[9:57:47]** right here and go into your web hooks  
**[9:57:50]** so in production we're going to click  
**[9:57:52]** add an endpoint but now we have to test  
**[9:57:54]** in a local environment so uh you need to  
**[9:57:57]** have the stripe CLI so click this number  
**[9:58:00]** one download the C the CLI and in here  
**[9:58:03]** you have the instructions for Windows  
**[9:58:05]** Linux Docker whatever you want I used  
**[9:58:07]** Homebrew it's the simplest for Mac OS  
**[9:58:10]** now you have to log in in your stripe  
**[9:58:11]** using the terminal so right here I have  
**[9:58:14]** prepared my terminal make sure that you  
**[9:58:16]** are inside your admin dashboard so go  
**[9:58:20]** ahead and navigate inside your admin  
**[9:58:22]** dashboard right here so it's the same  
**[9:58:24]** terminal that I have right here but this  
**[9:58:27]** one is already taken because I'm using  
**[9:58:29]** it to run the project so that's why I  
**[9:58:31]** opened the one here and inside of here  
**[9:58:34]** uh you're going to ahead and click this  
**[9:58:37]** and do the stripe  
**[9:58:40]** login great and now click enter right  
**[9:58:43]** here and you can see that I'm going to  
**[9:58:45]** get a message here uh allow stripe to  
**[9:58:48]** access your information with this  
**[9:58:50]** uh code right here let me just confirm  
**[9:58:52]** yes it's the same code and I'm going to  
**[9:58:54]** click allow access and there we go and I  
**[9:58:56]** can now close this  
**[9:58:58]** window and I'm going to go back here and  
**[9:59:01]** there we go it says that this step was  
**[9:59:03]** completed uh great and what we have to  
**[9:59:06]** do now is we have to run this second  
**[9:59:08]** command which is stripe listen--  
**[9:59:11]** forward2 let's go ahead and add that as  
**[9:59:14]** well and we're going to change this to  
**[9:59:17]** be  
**[9:59:18]** slash uh D- forward do Local Host 3,000  
**[9:59:22]** web hook like that and now you have your  
**[9:59:26]** signing secret so go ahead and copy this  
**[9:59:28]** secret right here and that is what we're  
**[9:59:30]** going to use to continue in this code  
**[9:59:33]** right here so I'm going to go ahead and  
**[9:59:35]** I'm going to create my web hook right  
**[9:59:37]** here so go inside your API create a new  
**[9:59:41]** folder web  
**[9:59:43]** hook and inside create a new file route.  
**[9:59:46]** DS like that go ahead and import stripe  
**[9:59:50]** stripe like that go ahead and import  
**[9:59:53]** headers uh  
**[9:59:55]** from next SL headers like that go ahead  
**[10:00:00]** and import next  
**[10:00:02]** response from next SL server go ahead  
**[10:00:06]** and import Stripe from at/ li/ stripe  
**[10:00:10]** import Prisma DB from atlib Prisma DB  
**[10:00:14]** and expert asynchronous function post  
**[10:00:16]** which takes the request which is a type  
**[10:00:18]** of request go ahead and get the body so  
**[10:00:21]** con body uh is going to be a wait  
**[10:00:24]** request. text so not request. Json  
**[10:00:27]** because this is a web hook and we need  
**[10:00:28]** special case for that con signature is  
**[10:00:31]** going to be headers doget stripe Das  
**[10:00:36]** signature like that as string and now  
**[10:00:40]** let's set the event to be stripe. event  
**[10:00:44]** like that go ahead and open the tri  
**[10:00:46]** block event is equal to stripe. webhook  
**[10:00:49]** hooks whoops. web  
**[10:00:52]** hooks. construct event like that go  
**[10:00:56]** ahead and pass body  
**[10:00:58]** signature and the last one is going to  
**[10:01:01]** have to be this which we just copied so  
**[10:01:03]** web Hood signing secret and I want to  
**[10:01:05]** keep that inside of my environment file  
**[10:01:07]** so I'm going to go ahead and add uh  
**[10:01:10]** stripe undor web hook undor secret like  
**[10:01:14]** this and I'm going to pass it here so  
**[10:01:15]** I'm going to use that here as the last  
**[10:01:18]** argument but under process. environment  
**[10:01:21]** of course and you can just go ahead and  
**[10:01:23]** add a a question exclamation point at  
**[10:01:26]** the end to fix the typescript error add  
**[10:01:29]** a catch here error which is the type of  
**[10:01:31]** any and just return new next  
**[10:01:34]** response uh open back takes web hook  
**[10:01:39]** error error. message with a status 400  
**[10:01:46]** like that uh great now let's go ahead  
**[10:01:48]** and let's get the session so con session  
**[10:01:51]** is equal event. dat. object as stripe.  
**[10:01:55]** checkout. session like that con address  
**[10:01:58]** is going to be session if it exists.  
**[10:02:02]** customer details. address and now we're  
**[10:02:05]** going to use uh basically an address can  
**[10:02:08]** have many components uh if you've seen  
**[10:02:10]** let me just click check out here again  
**[10:02:12]** so okay this is going to create another  
**[10:02:13]** order but it's fine you can see so the  
**[10:02:16]** address has a country an address line  
**[10:02:18]** one address line two postal code in city  
**[10:02:20]** and all of those are separate fields in  
**[10:02:22]** an object so we're going to go ahead and  
**[10:02:23]** create a function which is going to  
**[10:02:25]** generate that into one single string con  
**[10:02:28]** address  
**[10:02:30]** components like this address question  
**[10:02:33]** mark. line one address question mark.  
**[10:02:37]** line 2 address question mark. City  
**[10:02:41]** address question mark. State address  
**[10:02:44]** questionmark  
**[10:02:45]** dopal code address questionmark do  
**[10:02:49]** country like that and now we're going to  
**[10:02:52]** use that con address string is going to  
**[10:02:55]** be address  
**[10:02:58]** components do  
**[10:03:00]** filter get the individual component  
**[10:03:03]** check if it's not  
**[10:03:05]** null and then join what's left with a  
**[10:03:09]** comma and space perfect now let's go  
**[10:03:12]** ahead and check the event we want to  
**[10:03:14]** listen to that event is going to be so  
**[10:03:17]** if event. type  
**[10:03:19]** is identical to checkout. session.  
**[10:03:23]** completed like that in that case we're  
**[10:03:26]** going to go ahead and write const order  
**[10:03:28]** is equal await prism db. order.  
**[10:03:32]** update where so we're going to find that  
**[10:03:35]** order which we created in our checkout  
**[10:03:37]** right here we created this order but the  
**[10:03:40]** status is is paid false and we save the  
**[10:03:43]** order ID into metadata so we're going to  
**[10:03:45]** have to access that metadata here ID  
**[10:03:48]** session question mark  
**[10:03:50]** metadata question mark. order ID like  
**[10:03:53]** that and go ahead and give this a data  
**[10:03:55]** of is paid to True like that address is  
**[10:03:59]** going to be the address address string  
**[10:04:02]** like that phone is going to be session  
**[10:04:06]** question mark customer undor details  
**[10:04:09]** question mark phone 5 pipe empty string  
**[10:04:14]** and we're going to include order items  
**[10:04:16]** true because we're going to need to  
**[10:04:17]** modify them  
**[10:04:19]** great now let's go ahead and get our  
**[10:04:21]** product IDs because we we have to  
**[10:04:23]** archive all the products which have just  
**[10:04:25]** been bought so const product IDs are  
**[10:04:27]** equal to order. order Items Map order  
**[10:04:32]** item order item. product  
**[10:04:36]** ID and now await Prisma bb. product.  
**[10:04:40]** update  
**[10:04:41]** many  
**[10:04:43]** where so we're going to update all of  
**[10:04:45]** the products ID is in spread the product  
**[10:04:50]** IDs like that and pass in the data is  
**[10:04:53]** archive  
**[10:04:55]** true there we go and very important uh  
**[10:04:59]** at the end of this entire uh if Clause  
**[10:05:02]** at the end of this event go ahead and  
**[10:05:05]** return  
**[10:05:07]** new next response no and  
**[10:05:13]** a status of 200 like that great so that  
**[10:05:18]** finishes our web hook  
**[10:05:20]** let's go ahead and let's try this last  
**[10:05:21]** thing here so uh let's go ahead and copy  
**[10:05:24]** this and I'm just going to open a new  
**[10:05:26]** one I'm going to try and Trigger it from  
**[10:05:29]** here there we go so this works okay uh I  
**[10:05:33]** get a 401 let me just see I think  
**[10:05:36]** that's I think that's fine because we  
**[10:05:39]** don't have this event nothing for this  
**[10:05:42]** event so I think that's fine not 100%  
**[10:05:45]** sure uh yeah okay let's continue and  
**[10:05:50]** let's test our thing let's see if our  
**[10:05:52]** thing is working or not so I have I  
**[10:05:54]** think a couple of more orders here let's  
**[10:05:56]** see we have this order let's try and  
**[10:05:58]** finish this order so I'm going to add a  
**[10:06:00]** random mail.com right  
**[10:06:03]** here I'm going to type whatever here uh  
**[10:06:07]** I'm going to add a test number  
**[10:06:10]** here my name  
**[10:06:14]** here whatever we want here and click pay  
**[10:06:18]** and let's see if that is going to work  
**[10:06:21]** or not apparently it works so this is a  
**[10:06:24]** success and let's see what happened here  
**[10:06:27]** uh uh uh uh I think I'm seeing more  
**[10:06:29]** errors here let's see if anything  
**[10:06:31]** changed no nothing changed here uh I  
**[10:06:33]** think our web Hook is not working as  
**[10:06:35]** intended so I'm going to go ahead and  
**[10:06:37]** debug that a little bit and I I think I  
**[10:06:39]** know what's the issue the issue is we  
**[10:06:41]** are running on Local Host 3000 SL web  
**[10:06:44]** hook because that's what I told you to  
**[10:06:45]** do but in fact when we should be doing  
**[10:06:48]** it on slash API SL web hook like that  
**[10:06:52]** and now I think we can even try this  
**[10:06:54]** thing right here with the payment intent  
**[10:06:57]** succeeded and I think we we will get a  
**[10:07:00]** yeah now we have a 200 yeah sorry it was  
**[10:07:03]** locost 3000 apiap hook my apologies and  
**[10:07:07]** now let's hope that this is working now  
**[10:07:10]** so I'm going to go here and let's let's  
**[10:07:13]** add something to my card right here so  
**[10:07:15]** I'm going to add this shirt I'm going to  
**[10:07:17]** check out and I'm just gonna add  
**[10:07:21]** whatever uh in here  
**[10:07:23]** [Music]  
**[10:07:27]** so uh uh  
**[10:07:30]** uh  
**[10:07:35]** okay so this is all test so you can  
**[10:07:37]** write write whatever you  
**[10:07:39]** want okay let's see looks promising okay  
**[10:07:44]** let's see here apparently everything's  
**[10:07:46]** fine and let's refresh here and there we  
**[10:07:49]** go we have successfully finished the  
**[10:07:52]** entire flow between the stripe and the  
**[10:07:55]** orders and the frontend everything  
**[10:07:58]** beautiful beautiful project uh all we  
**[10:08:01]** have to do now is we have to finish this  
**[10:08:03]** overview page so let's go ahead and  
**[10:08:05]** let's do that now so let's go I'm going  
**[10:08:08]** to collapse everything here all of this  
**[10:08:11]** is working just fine let's go inside of  
**[10:08:13]** our app dashboard inside of routes  
**[10:08:16]** inside this page. DSX right here and I'm  
**[10:08:20]** going to modify this just a little bit  
**[10:08:21]** so we're not going to fetch the store  
**[10:08:24]** instead um we're not going to fetch  
**[10:08:26]** anything just yet um first let's go  
**[10:08:29]** ahead and let's just um let's do some  
**[10:08:31]** styling so class name is going to be  
**[10:08:34]** flex-all right here let's go ahead and  
**[10:08:37]** div this div a class name of flex D1  
**[10:08:41]** space- y-4  
**[10:08:43]** p-8 and  
**[10:08:46]** pt-6 and inside I'm going to use the  
**[10:08:48]** heading component  
**[10:08:50]** from components UI heading like this and  
**[10:08:53]** I'm going to write a title of  
**[10:08:55]** dashboard and a  
**[10:08:57]** description of overview of your store  
**[10:09:02]** like that and let's give this a  
**[10:09:06]** separator from components UI separator  
**[10:09:09]** like this it's so much nicer to develop  
**[10:09:11]** with shat CN rather than uh whatever we  
**[10:09:14]** had to do to make this store right uh  
**[10:09:17]** great now uh just below this go go ahead  
**[10:09:19]** and write class name grid Gap D4 grid  
**[10:09:24]** d-3 and now we're going to work with  
**[10:09:26]** some cards so go ahead back to UI shat  
**[10:09:29]** CN UI and what we have to do is we have  
**[10:09:32]** to find the card  
**[10:09:34]** component and we have to install that so  
**[10:09:36]** let's go ahead and add npx shat cnii  
**[10:09:39]** latest ad card so I'm going to go in my  
**[10:09:41]** terminal right here and I'm going to  
**[10:09:44]** write npx shat cn- latest at card and  
**[10:09:47]** press Y and then mpm run Dev again great  
**[10:09:51]** so now we have the card and we can go  
**[10:09:53]** ahead and go back here and let's go card  
**[10:09:57]** from components UI  
**[10:09:59]** card like that let's give it a card  
**[10:10:02]** header from components UI card header  
**[10:10:05]** like like that total  
**[10:10:08]** revenue let's see oh and refresh your  
**[10:10:11]** page of course and make sure you're  
**[10:10:12]** importing the card from  
**[10:10:14]** here there we go so total revenue right  
**[10:10:17]** here uh let's give this class name of  
**[10:10:20]** text- smm and font D  
**[10:10:23]** medium okay uh and let's give it this a  
**[10:10:27]** dollar sign icon from Lucid react and  
**[10:10:32]** Lucid react is going to have a class  
**[10:10:35]** name oh my apologies okay uh let's stop  
**[10:10:39]** now and what I want you to do is move  
**[10:10:41]** the dollar sign inside of the card  
**[10:10:43]** header like this and we're going to use  
**[10:10:47]** this for card title so import card title  
**[10:10:51]** and wrap the total revenue inside the  
**[10:10:53]** card title like that and give card title  
**[10:10:56]** a class name of tax- smm and font D  
**[10:10:58]** medium but this top one is going to have  
**[10:11:01]** a different class it's going to be Flex  
**[10:11:03]** Flex D row items Das Center justify Das  
**[10:11:07]** between uh space- y- Z and  
**[10:11:11]** pb-2 like that so they're aligned now  
**[10:11:14]** and go ahead and give this a class name  
**[10:11:15]** of h-4 W-4 text- muted D4  
**[10:11:21]** foreground like that all right so we  
**[10:11:23]** have the card header now let's go ahead  
**[10:11:25]** and do the card content inside so import  
**[10:11:29]** that from card as well make sure you  
**[10:11:30]** don't accidentally import it from Prisma  
**[10:11:33]** and here I'm going to do a  
**[10:11:35]** div uh with class name of text D2 Excel  
**[10:11:38]** and font Das  
**[10:11:40]** bold and uh let's go ahead and just run  
**[10:11:47]** form form which you import from at/  
**[10:11:51]** liu. format and just write a random  
**[10:11:54]** number inside there we go so it says our  
**[10:11:56]** total revenue uh right here uh great now  
**[10:11:59]** let's go ahead and I'm just going to  
**[10:12:01]** copy this entire  
**[10:12:03]** card and I'm going to paste it make sure  
**[10:12:06]** you copied it  
**[10:12:08]** correctly like this okay and in this  
**[10:12:10]** second field right here I'm going to  
**[10:12:12]** call this uh  
**[10:12:14]** sales like this and my sales is going to  
**[10:12:18]** have have a different icon is going to  
**[10:12:21]** have credit card icon so copy that from  
**[10:12:23]** Lucid react as well I'm just going to  
**[10:12:25]** move this to the  
**[10:12:27]** top like this okay so we have the sales  
**[10:12:30]** and it's not going to be formatted  
**[10:12:32]** instead it's going to say something like  
**[10:12:33]** plus 25 something like this uh great and  
**[10:12:37]** I'm going to copy the card again one  
**[10:12:38]** last time and this one is going to be uh  
**[10:12:43]** products in stock like that with a  
**[10:12:47]** capital in there we go so products in  
**[10:12:49]** stock and it's not going to use the  
**[10:12:51]** credit card it's going to use the  
**[10:12:53]** package icon from Lucid  
**[10:12:55]** react there that looks better and we can  
**[10:12:58]** just write the actual count like I don't  
**[10:13:01]** know  
**[10:13:02]** 12 like that perfect so let's now create  
**[10:13:05]** functions which are going to actually  
**[10:13:06]** fill these values so first we need the  
**[10:13:09]** total revenue so cons total  
**[10:13:13]** revenue and just an empty function go  
**[10:13:16]** ahead and copy this this one is going to  
**[10:13:18]** be uh sales count and this one is going  
**[10:13:22]** to be stock count so first let's go  
**[10:13:24]** ahead and do the total revenue using a  
**[10:13:27]** weight uh get total  
**[10:13:31]** revenue and we're going to pass in  
**[10:13:33]** params that store ID like that so now we  
**[10:13:37]** have to create this go ahead and create  
**[10:13:39]** a completely new folder called actions  
**[10:13:42]** and inside create a new file get-  
**[10:13:45]** total-revenue  
**[10:13:46]** dots like that and in here what we're  
**[10:13:50]** going to do is we're going to import  
**[10:13:51]** Prisma like that export con get total  
**[10:13:56]** revenue it's going to be an synchronous  
**[10:13:58]** function which takes the store ID which  
**[10:14:00]** is a type of string and inside we're  
**[10:14:03]** going to get the paid orders so con paid  
**[10:14:05]** orders are going to be await  
**[10:14:09]** Prisma db. order. find many so we're  
**[10:14:13]** going to find all  
**[10:14:15]** orders where the store ID is this store  
**[10:14:20]** ID right here so we can just pass that  
**[10:14:21]** like this and the state of paid is true  
**[10:14:24]** meaning the web hook uh stripe confirmed  
**[10:14:26]** that it was actually paid for and we're  
**[10:14:29]** going to include order items  
**[10:14:33]** include product through like that and  
**[10:14:37]** now let's go ahead and write cons total  
**[10:14:39]** revenue is equal to paid orders.  
**[10:14:43]** reduce  
**[10:14:46]** total and Order  
**[10:14:50]** go ahead and open the arrow function  
**[10:14:52]** here and just give this a default of  
**[10:14:56]** zero and then write const order total is  
**[10:15:00]** equal to order. order items.  
**[10:15:04]** reduce order some item open this Arrow  
**[10:15:09]** function give this a default value of  
**[10:15:11]** zero as well and write return order sum  
**[10:15:16]** plus item. product. price. two number  
**[10:15:19]** number like that and then return total  
**[10:15:23]** plus order total so basically we iterate  
**[10:15:26]** over all orders and then over all order  
**[10:15:29]** items and then uh we combine the prices  
**[10:15:33]** of all of those great and what you have  
**[10:15:35]** to do is return total  
**[10:15:37]** revenue like that perfect so let's go  
**[10:15:41]** back to page and let's go ahead get  
**[10:15:43]** total revenue from actions get total  
**[10:15:46]** revenue uh right here and let's see  
**[10:15:49]** I'm going to use this get total revenue  
**[10:15:51]** instead of this hardcoded 100 right here  
**[10:15:54]** and I think I should have just $39  
**[10:15:56]** because in my orders yes that's the only  
**[10:15:59]** thing I have purchased this random shirt  
**[10:16:01]** which has the paid status so that's the  
**[10:16:03]** only Revenue that I actually have great  
**[10:16:06]** now for the sales count uh we're going  
**[10:16:08]** to do a similar function called get  
**[10:16:10]** sales count so you can just copy this  
**[10:16:11]** and paste it and name it get- sales  
**[10:16:15]** dount like this uh so export con get  
**[10:16:21]** sales count and what we're going to do  
**[10:16:24]** inside is a bit simpler so no need to  
**[10:16:26]** calculate these things uh we're going to  
**[10:16:28]** get const sales count to be  
**[10:16:32]** order.  
**[10:16:34]** count we're not going to include  
**[10:16:36]** anything and we're just going to use the  
**[10:16:38]** store ID and is paid and return the  
**[10:16:40]** sales count like this there we go now  
**[10:16:44]** inside of here we can replace this with  
**[10:16:46]** a weit get sales count  
**[10:16:49]** and pam. store ID like that and use this  
**[10:16:53]** sales count uh inside of this after the  
**[10:16:56]** plus and it's going to say only one  
**[10:16:58]** because that's the only sale that I have  
**[10:17:01]** and for the products in stock again it's  
**[10:17:03]** going to be similar we can copy the  
**[10:17:05]** sales count this time and write uh get  
**[10:17:09]** Dash uh stock Das count let's name it  
**[10:17:13]** that get stock count like that and the  
**[10:17:18]** way it's going to function it's going to  
**[10:17:19]** be a synchronous function yes this is  
**[10:17:21]** going to be stock account and we're  
**[10:17:24]** going to search for products so product  
**[10:17:28]** and in the inside the store ID which is  
**[10:17:31]** not archived like  
**[10:17:33]** this so This should now return one I  
**[10:17:38]** think oh I did not add it anywhere uh  
**[10:17:41]** let's go back into page right here uh  
**[10:17:44]** change this to a wait get stock count  
**[10:17:48]** Rams that store ID and use the stock  
**[10:17:51]** account uh right here instead of the  
**[10:17:54]** hardcoded 12 like that there we go it  
**[10:17:57]** says one even though I have two products  
**[10:18:00]** that's because I purchased one of them  
**[10:18:01]** so archived is true for the random shirt  
**[10:18:04]** perfect it's it's working exactly as we  
**[10:18:07]** intended uh great uh and now what I have  
**[10:18:11]** to do is create the graph functionality  
**[10:18:14]** so let's go ahead and let's go all the  
**[10:18:16]** way down here uh so where these last two  
**[10:18:19]** divs are and open a new card inside give  
**[10:18:23]** it a class name of call- span das4 like  
**[10:18:28]** that a card  
**[10:18:30]** header which is going to have a card  
**[10:18:33]** title inside which is going to say  
**[10:18:35]** overview like that and a card content  
**[10:18:39]** here which is going to have a class name  
**[10:18:43]** of  
**[10:18:45]** pl-2 and it's going to have the overview  
**[10:18:47]** component which which we don't have and  
**[10:18:50]** it's going to accept data which for now  
**[10:18:52]** can just be an empty array so let's go  
**[10:18:54]** ahead uh and let's create that uh  
**[10:18:57]** overview components so go inside of the  
**[10:19:00]** components folder and just create a new  
**[10:19:03]** file  
**[10:19:05]** overview. DSX like that and we need to  
**[10:19:08]** install a new package called recharts so  
**[10:19:10]** I'm going to go ahead and write mpm in  
**[10:19:13]** install recharts like  
**[10:19:16]** that so this right here here make sure  
**[10:19:19]** you have that installed and after it's  
**[10:19:22]** done I'm going to rerun uh my  
**[10:19:24]** application so npm install recharge and  
**[10:19:27]** mpm run Dev and I'm going to refresh  
**[10:19:30]** right here and I'm going to mark this as  
**[10:19:32]** use client like that and let's go ahead  
**[10:19:35]** and import  
**[10:19:37]** bar bar  
**[10:19:39]** chart responsive  
**[10:19:43]** container xaxis and Y AIS from recharts  
**[10:19:49]** like that and then interface  
**[10:19:52]** overview props  
**[10:19:55]** data let's give it an any type and  
**[10:19:58]** Export const overview is going to be  
**[10:20:01]** react.  
**[10:20:03]** FC overview  
**[10:20:09]** props like  
**[10:20:13]** that uh  
**[10:20:16]** over like this okay okay and it's going  
**[10:20:20]** to return sorry it's going to have  
**[10:20:22]** data and it's going to return responsive  
**[10:20:28]** container go ahead and give it a width  
**[10:20:32]** of 100% and height of  
**[10:20:35]** 350 like that bar chart component with a  
**[10:20:40]** data of data like that  
**[10:20:44]** xaxis which is a self closing tag like  
**[10:20:46]** this with a data key of name and Stroke  
**[10:20:51]** of hashtag uh 1 2 3 1 2 3 like this uh  
**[10:20:56]** font size is going to be  
**[10:20:59]** 12 uh pick line is going to be false  
**[10:21:03]** axis line is going to be  
**[10:21:06]** pulse you can go ahead and copy  
**[10:21:09]** this but this time instead of xaxis it's  
**[10:21:12]** going to be y AIS data key uh is uh  
**[10:21:16]** doesn't exist here great so this is 12  
**[10:21:19]** thick line access key and just write  
**[10:21:22]** thick  
**[10:21:24]** formit take the value and return a  
**[10:21:28]** dollar  
**[10:21:29]** sign dollar sign dollar sign value like  
**[10:21:33]** that so double dollar sign because one  
**[10:21:35]** of them is a special object and one is  
**[10:21:37]** the actual dollar uh great and inside of  
**[10:21:41]** here add a bar with data key  
**[10:21:45]** total fill is going to be # 3 4 9 8 DB  
**[10:21:52]** radius is going to be an array 4 comma 4  
**[10:21:56]** comma 0 comma 0 and it's a self closing  
**[10:22:00]** tag like this and now go back in page  
**[10:22:04]** and import that overview component so  
**[10:22:07]** import overview  
**[10:22:09]** from components overview like that and  
**[10:22:14]** save  
**[10:22:15]** this and there we go okay so now we have  
**[10:22:18]** an empty uh component right here let me  
**[10:22:21]** just check if what I uh did was correct  
**[10:22:25]** all right so I think it's working it's  
**[10:22:27]** not explaining anything because  
**[10:22:28]** obviously we have not passed it any data  
**[10:22:31]** so now what we have to do is we have to  
**[10:22:32]** create a function that is going to  
**[10:22:34]** organize our data for the graph Revenue  
**[10:22:37]** so let's go ahead and do that uh I'm  
**[10:22:39]** going to go ahead and I'm going to copy  
**[10:22:41]** get sales count for example and rename  
**[10:22:44]** this to get- graph D Revenue like that  
**[10:22:49]** and let's call that get graph  
**[10:22:53]** revenue and let's go  
**[10:22:55]** ahead and first let's find the paid  
**[10:22:58]** orders So const Paid orders are going to  
**[10:23:01]** be prism db. order uh. find  
**[10:23:07]** many like this where store ID is paid is  
**[10:23:11]** true and we are going to include order  
**[10:23:14]** items and we are going to include  
**[10:23:17]** product  
**[10:23:18]** through like that uh now let's go ahead  
**[10:23:22]** before we return anything let's go ahead  
**[10:23:23]** and write con monthly revenue is going  
**[10:23:27]** to be uh a type of an object which takes  
**[10:23:31]** uh the key which is a number and another  
**[10:23:35]** number like that for now it's going to  
**[10:23:38]** be empty now we're going to go and  
**[10:23:41]** iterate over all of our paid orders and  
**[10:23:44]** we are going to uh add them to this  
**[10:23:47]** monthly Revenue so for const order of  
**[10:23:51]** paid  
**[10:23:54]** orders const month is equal to order.  
**[10:23:58]** created at. getet  
**[10:24:01]** month let revenue for order is zero for  
**[10:24:08]** con item of order. order  
**[10:24:12]** items revenue for order plus equals item  
**[10:24:18]** do  
**[10:24:19]** product. price. to number so we're going  
**[10:24:21]** to add that price and then monthly  
**[10:24:25]** revenue for that month is going to be  
**[10:24:29]** monthly monthly revenue for that month  
**[10:24:34]** if it's not if it's not available then  
**[10:24:36]** by default it's zero plus revenue for  
**[10:24:39]** this order in this for Loop great and  
**[10:24:43]** now let's go ahead and create the graph  
**[10:24:44]** data so I'm going to write con graph  
**[10:24:48]** data  
**[10:24:48]** to be equal to uh well we have to create  
**[10:24:51]** an interface let's go here and write  
**[10:24:53]** interface W  
**[10:24:57]** data name String and total number like  
**[10:25:02]** that so that's going to be graph data  
**[10:25:06]** right here and it's going to be an array  
**[10:25:08]** of those so that's the actual type and  
**[10:25:12]** open an empty array here and go ahead  
**[10:25:14]** and write  
**[10:25:16]** name Jan total zero and go ahead and  
**[10:25:21]** copy this 12 times and we're going to  
**[10:25:23]** add this for each month so next is  
**[10:25:26]** February then we have the March we have  
**[10:25:29]** the April we have the may we have the  
**[10:25:35]** June  
**[10:25:37]** July uh what's next August  
**[10:25:41]** September  
**[10:25:43]** October  
**[10:25:45]** November and December right 1 2 3 4 5 6  
**[10:25:50]** 7 8 9 10 11 12 I think that's correct  
**[10:25:54]** okay uh and now for const month in  
**[10:25:58]** monthly  
**[10:26:00]** Revenue graph data par in month. total  
**[10:26:07]** is going to be equal to monthly Revenue  
**[10:26:10]** Pars in month like that and return the  
**[10:26:14]** graph  
**[10:26:16]** data let's go ahead and and let's test  
**[10:26:18]** if this works so I'm going to go back uh  
**[10:26:21]** inside of my page.  
**[10:26:23]** DSX I'm going to H con grab Revenue  
**[10:26:27]** await get graph revenue for Rams the  
**[10:26:30]** store ID and let's pass in the graph  
**[10:26:33]** Revenue to the data right here and let's  
**[10:26:37]** see if that is going to trigger anything  
**[10:26:39]** and there we go in the June uh you can  
**[10:26:42]** see how the bar goes close to the $40  
**[10:26:44]** because that's what we made uh great so  
**[10:26:47]** you officially finish  
**[10:26:48]** the entire project there is nothing left  
**[10:26:51]** to do yes we have this hydration order  
**[10:26:53]** I'll try and search how to do that but  
**[10:26:56]** that's pretty pretty much it uh I don't  
**[10:26:58]** know how much time we have left on  
**[10:26:59]** YouTube there's a limit for 12 hours so  
**[10:27:01]** there's definitely some stuff that I  
**[10:27:03]** missed uh but you can always go into my  
**[10:27:06]** Discord or uh the GitHub  
**[10:27:08]** repository and from there you can uh ask  
**[10:27:11]** whatever you want for example uh you can  
**[10:27:13]** see that there's no skeleton there's no  
**[10:27:15]** loading States uh we simply don't have  
**[10:27:17]** time for that uh after I finish this  
**[10:27:19]** part of the video I'm going to check how  
**[10:27:20]** much time is left so maybe I'm  
**[10:27:21]** contradicting myself maybe we do have  
**[10:27:23]** time but there is a limit and I think  
**[10:27:25]** I'm very very close to it and I want to  
**[10:27:27]** upload everything in one part uh great  
**[10:27:30]** let's go ahead and uh see what's  
**[10:27:33]** next but before I leave uh I just want  
**[10:27:36]** to create a theme provider so I forgot  
**[10:27:38]** the dark mode Let's go ahead and do that  
**[10:27:40]** uh so I'm going to close everything here  
**[10:27:42]** going into shaten going into dark mode  
**[10:27:45]** right here and first thing we have to do  
**[10:27:47]** is create a theme provider so go into  
**[10:27:49]** the app go into  
**[10:27:51]** providers theme- provider. DSX and you  
**[10:27:55]** can just copy this entire thing and  
**[10:27:57]** paste it here so obviously we need next  
**[10:28:00]** Dash themes let's go ahead and install  
**[10:28:02]** that so I'm going to close this and npm  
**[10:28:04]** install next- themes make sure you  
**[10:28:08]** install this so let's just go ahead and  
**[10:28:10]** wait for this to  
**[10:28:12]** install there we go and npm run Dev  
**[10:28:15]** again perfect uh so now we have that and  
**[10:28:18]** we have to add this to our Lo root  
**[10:28:20]** layout so save this go inside app inside  
**[10:28:24]** layout and just add this uh and wrap the  
**[10:28:29]** entire uh like this theme providers from  
**[10:28:31]** theme provider and wrap everything all  
**[10:28:34]** of our models everything just wrap them  
**[10:28:37]** and let's go ahead and give it some uh  
**[10:28:39]** attribute is going to be class default  
**[10:28:43]** theme is going to be  
**[10:28:45]** system and we also need  
**[10:28:49]** enable system prop right here and I  
**[10:28:52]** think this already might turn this into  
**[10:28:54]** dark mode for me because I use dark mode  
**[10:28:57]** by  
**[10:28:57]** default uh let's just wait for this to  
**[10:29:00]** load I I think no okay not uh let's see  
**[10:29:06]** if I did something wrong or if I'm if  
**[10:29:09]** I'm able to trigger it in any way so  
**[10:29:10]** what if I choose dark by default and  
**[10:29:14]** then refresh there we go yeah so you can  
**[10:29:16]** see how dark mode works now now I don't  
**[10:29:19]** know why it's not working for my system  
**[10:29:20]** because my system is definitely dark  
**[10:29:22]** okay now it's working uh and let's add  
**[10:29:25]** the toggle right here so if you want to  
**[10:29:28]** you can use this one or you can you can  
**[10:29:31]** basically do whatever you want yeah I'm  
**[10:29:32]** going to just copy this entire thing so  
**[10:29:34]** I'm going to copy this I'm going to go  
**[10:29:35]** inside of my components and I'm going to  
**[10:29:38]** call this them- toggle. DSX and I will  
**[10:29:42]** paste this entire thing we already have  
**[10:29:44]** the we already have the drop downs and  
**[10:29:47]** I'm going to go into inside my nav bar  
**[10:29:49]** right here and alongside the user button  
**[10:29:51]** I'm going to add theme  
**[10:29:54]** toggle uh yeah why is it not  
**[10:29:58]** here oh let's rename It theme toggle and  
**[10:30:02]** now I think it it will be found beam  
**[10:30:05]** toggle there we go from do slash  
**[10:30:09]** components theme  
**[10:30:11]** toggle I will refresh here and there we  
**[10:30:13]** go now I can click here for light mode  
**[10:30:17]** system dark mode light perfect  
**[10:30:22]** great all right so now I'm going to wrap  
**[10:30:25]** this up by fixing this hydration errors  
**[10:30:28]** that we are having uh oh okay this is a  
**[10:30:31]** different thing fixing this hydration  
**[10:30:32]** errors that we're having in the client  
**[10:30:35]** uh and let's actually go into summary  
**[10:30:36]** right here just to wrap all of the  
**[10:30:38]** things up so we're going to disable the  
**[10:30:40]** checkout button if item uh sorry if  
**[10:30:44]** cart what are we ordering about just a  
**[10:30:46]** second uh items okay so if items. length  
**[10:30:50]** is equal to zero in that case we're  
**[10:30:53]** going to disable this button right and  
**[10:30:56]** okay and let me just go inside of the  
**[10:30:58]** button and let's use this disabled prop  
**[10:31:01]** to and actually assign it so disabled  
**[10:31:04]** disabled like that there we go now it's  
**[10:31:08]** disabled uh okay so that's fixed now uh  
**[10:31:11]** I'm going to try the mountain thing  
**[10:31:13]** again so is mounted set is mounted use  
**[10:31:17]** state  
**[10:31:19]** fulse uh use  
**[10:31:24]** effect set is mounted false whoops  
**[10:31:30]** true if is mounted return  
**[10:31:36]** null uh uh uh okay let's try moving this  
**[10:31:39]** up  
**[10:31:41]** here  
**[10:31:45]** uh oh I'm I'm sorry I'm getting tired  
**[10:31:48]** it's because of the exclamation point  
**[10:31:50]** that was pretty I'm pretty sure that was  
**[10:31:52]** the that was the same thing as the first  
**[10:31:54]** time I'm sorry uh okay so yeah it  
**[10:31:57]** doesn't matter where you move the use  
**[10:31:58]** effect sorry uh okay and now let's go  
**[10:32:01]** ahead and let's commit all of this and  
**[10:32:03]** let's go ahead and deploy it uh on  
**[10:32:05]** versal so the first thing we have to do  
**[10:32:08]** is we have to create a new repository  
**[10:32:11]** for the admin so admin is the first  
**[10:32:13]** thing we have to deploy go ahead and  
**[10:32:15]** name this uh e-commerce admin video for  
**[10:32:19]** example it's going to be private for me  
**[10:32:22]** and I'm just going to create the  
**[10:32:24]** repository uh I'm going to go and shut  
**[10:32:26]** down the app for now and I'm going to  
**[10:32:29]** commit everything so get add get  
**[10:32:31]** commit final like that and let's use  
**[10:32:35]** this one use or use or push an existing  
**[10:32:38]** repository from the command line so this  
**[10:32:40]** second option here and that should push  
**[10:32:43]** that right here so if I refresh that's  
**[10:32:45]** going to be ready great now we have to  
**[10:32:47]** the same thing for the store so let's go  
**[10:32:49]** ahead here I'm going to go in my GitHub  
**[10:32:52]** again I'm going to go ahead and create a  
**[10:32:54]** new repository it's going to be named  
**[10:32:56]** e-commerce Das um store- video like this  
**[10:33:01]** it's going to be private I'm going to go  
**[10:33:02]** in my terminal and commit all of the  
**[10:33:04]** changes so get  
**[10:33:07]** add all right and click create  
**[10:33:10]** repository right  
**[10:33:12]** here now go ahead and copy this line  
**[10:33:15]** right here the second one and paste it  
**[10:33:17]** right here and that should uh enable  
**[10:33:20]** this repository great now I remembered  
**[10:33:22]** we have to go back into the admin so go  
**[10:33:24]** back into your admin and go inside uh  
**[10:33:27]** package.json right here and go inside of  
**[10:33:31]** here and add post install script Prisma  
**[10:33:36]** generate like this great if you want you  
**[10:33:39]** can also go ahead and run npm run lint  
**[10:33:41]** so mpm run link let's see if we have any  
**[10:33:43]** errors here uh no Sint warnings great  
**[10:33:47]** get add get commit pix post install  
**[10:33:52]** Prisma make sure you push this change  
**[10:33:54]** for uh  
**[10:33:57]** Prisma okay and I'm going to do the same  
**[10:33:59]** thing here mpm run link uh there is no  
**[10:34:02]** Prisma in the front end part so no need  
**[10:34:04]** to change that great and now that we  
**[10:34:07]** have that let's go ahead inversal  
**[10:34:11]** doc and I'm going to go ahead and click  
**[10:34:14]** add new project and I'm going to import  
**[10:34:17]** so first you have to do the admin so  
**[10:34:19]** let's go ahead and choose the admin  
**[10:34:21]** right here and let's go ahead and choose  
**[10:34:23]** the environment variables so I'm going  
**[10:34:24]** to go in my environment file right here  
**[10:34:27]** I'm going to copy everything uh yeah  
**[10:34:31]** that's all we can do we can copy  
**[10:34:32]** everything and just paste it inside  
**[10:34:34]** there we go and go ahead and click  
**[10:34:36]** deploy I'm going to pause the video and  
**[10:34:38]** I'm going to go back uh if if it has an  
**[10:34:41]** error I'm going to show you the error  
**[10:34:42]** and we're going to fix them together if  
**[10:34:44]** not uh you're just going to see how it  
**[10:34:45]** looks when it's finished all right so  
**[10:34:47]** there we go it works for me right here  
**[10:34:50]** and now let me just click here to see  
**[10:34:52]** okay I have the new URL e-commerce admin  
**[10:34:55]** video versal doapp and you can see how I  
**[10:34:57]** have to log in so let me go back to my  
**[10:35:00]** dashboard right here and what I need  
**[10:35:02]** from here is the URL so I can either  
**[10:35:06]** copy it from here so e-commerce admin  
**[10:35:08]** video uh like here and now I have to go  
**[10:35:11]** back inside and we're going to change  
**[10:35:12]** the environment right here so I'm going  
**[10:35:15]** to change this public uh URL  
**[10:35:18]** uh I'm going to replace the Local Host  
**[10:35:19]** right here with the just make sure it's  
**[10:35:23]** a proper URL so I past it with with a  
**[10:35:25]** double slash make sure you remove that  
**[10:35:27]** like this so this is you don't have to  
**[10:35:28]** commit this because environment file is  
**[10:35:30]** is in get ignore but I'm just preparing  
**[10:35:32]** for this so go into versal decom inside  
**[10:35:35]** uh here and add a new project here but  
**[10:35:37]** this time it's going to be for the store  
**[10:35:39]** so go ahead and import the store so make  
**[10:35:43]** sure you've uh deployed the admin first  
**[10:35:46]** now we have the store  
**[10:35:48]** and the environment variables for that  
**[10:35:50]** are going to be this one so you can go  
**[10:35:51]** ahead and copy and paste them here so it  
**[10:35:53]** uses that uh deployed admin and go ahead  
**[10:35:57]** and just click deploy right here I'm  
**[10:35:59]** going to pause again and show you if  
**[10:36:01]** there are any errors or if that is  
**[10:36:03]** successful as well and then we're not  
**[10:36:05]** done we have to change some variables  
**[10:36:07]** for stripe uh and we have to change the  
**[10:36:10]** front end variable right here so right  
**[10:36:12]** now it's pointing for Local Host it's  
**[10:36:14]** not going to work right so we have to  
**[10:36:16]** get this URL the deploy store so I'm  
**[10:36:19]** going to pause the video and show you  
**[10:36:20]** how to do  
**[10:36:21]** that all right looks like this is  
**[10:36:24]** successful as well so let me just click  
**[10:36:26]** here and yeah so it's loading uh from my  
**[10:36:29]** admin dashboard which is also deployed  
**[10:36:31]** perfect and now what I have to do is I  
**[10:36:33]** have to copy this URL for the store and  
**[10:36:36]** I have to go in my settings right here  
**[10:36:38]** in my environment variables right here  
**[10:36:41]** and I have to change the frontend store  
**[10:36:43]** URL from Local Host to the new store  
**[10:36:47]** like like this and I'm going to click  
**[10:36:48]** save for that and now I have to go back  
**[10:36:51]** into stripe.com right here in my  
**[10:36:54]** dashboard and I have to add the proper  
**[10:36:57]** signing key so right now we're using the  
**[10:36:59]** Local Host signing key I have to change  
**[10:37:01]** that so I'm going to developers right  
**[10:37:04]** here and go into web Hooks and you can  
**[10:37:07]** see we have local listeners but we don't  
**[10:37:09]** have any hosted endpoints so click plus  
**[10:37:11]** to add an endpoint here and the endpoint  
**[10:37:14]** URL in this case has to be this deployed  
**[10:37:18]** the dashboard so let me just find it so  
**[10:37:20]** this one e-commerce admin video slash  
**[10:37:23]** API SL web hook right so that is our  
**[10:37:28]** Endo uh and we have to select some  
**[10:37:31]** events so go ahead and select the event  
**[10:37:33]** for checkout and let's see in the web  
**[10:37:36]** hook we are listening to an event called  
**[10:37:38]** checkout. session. completed so click  
**[10:37:42]** that one and click add events and click  
**[10:37:45]** add endpoint and now click reveal on  
**[10:37:48]** this signing secret and copy it and go  
**[10:37:51]** back inside uh where you changed the  
**[10:37:54]** frontend URL where is that oh it's at  
**[10:37:57]** the top now okay and change the stripe  
**[10:38:00]** web hook secret so in addit here and  
**[10:38:03]** change that to the new one and click  
**[10:38:06]** save and now you have to redeploy so go  
**[10:38:08]** into deployments choose the last one  
**[10:38:11]** which is successful and click redeploy  
**[10:38:13]** make sure you don't check this and so  
**[10:38:16]** leave this as it is and empty and click  
**[10:38:18]** redeploy and I'm going to wait again and  
**[10:38:21]** I'm going to go ahead and test the app  
**[10:38:23]** to see if it's  
**[10:38:24]** working great so both of my applications  
**[10:38:27]** are deployed right now let's go ahead  
**[10:38:30]** and let's play around so I want to  
**[10:38:31]** change this billboard explor the a  
**[10:38:34]** special collection to something else I'm  
**[10:38:36]** going to change this to I don't know  
**[10:38:39]** everything 20% off and save the changes  
**[10:38:43]** and let's see if that is working as  
**[10:38:45]** intended it does in production beautiful  
**[10:38:48]** let's check the light mode it works and  
**[10:38:51]** what I'm interested in is the stripe so  
**[10:38:54]** let's go ahead I'm going to zoom in uh  
**[10:38:56]** zoom out here a little bit it's waiting  
**[10:38:58]** for events I think the uh Endo is  
**[10:39:01]** correct let's add this to the cart I'm  
**[10:39:04]** going to go inside and I'm going to  
**[10:39:06]** click check out  
**[10:39:08]** here let's see looks like this is  
**[10:39:10]** working I'm going to refresh here there  
**[10:39:12]** we go we have an order which is not paid  
**[10:39:15]** I'm going to add a dummy  
**[10:39:18]** uh email I'm going to add a random phone  
**[10:39:25]** number my name random  
**[10:39:30]** addresses and click pay and let's see if  
**[10:39:34]** that's going to trigger any event if we  
**[10:39:37]** set up this  
**[10:39:39]** correctly so I'm going to refresh this  
**[10:39:42]** and there we go looks like it's working  
**[10:39:44]** I will refresh this manually to see uh  
**[10:39:47]** there we go checkout session completed  
**[10:39:49]** you can see that we are successfully in  
**[10:39:51]** production with stripe the dashboard is  
**[10:39:55]** working everything is working sales too  
**[10:39:58]** Revenue has increased and no products in  
**[10:40:00]** stock my entire store is now empty  
**[10:40:02]** because all of my products are archived  
**[10:40:05]** amazing the app works amazingly thank  
**[10:40:08]** you so much for following this tutorial  
**[10:40:10]** if you want to go full production you do  
**[10:40:12]** have to CH uh turn out of test mode but  
**[10:40:14]** for that you have to activate your  
**[10:40:16]** account so you have to register your  
**[10:40:18]** business or whatever the stripe requires  
**[10:40:20]** thank you so much for watching this  
**[10:40:21]** tutorial remember to leave a like share  
**[10:40:23]** and subscribe and see you in the next  
**[10:40:25]** one I just remember there's one more  
**[10:40:28]** thing we have to do so we can add to  
**[10:40:30]** card using this but we cannot add to  
**[10:40:32]** card using this this button does nothing  
**[10:40:36]** and same thing in the preview model it  
**[10:40:38]** does nothing so let's just go ahead and  
**[10:40:39]** enable that so I'm going to remove that  
**[10:40:41]** from the store right here and I'm going  
**[10:40:42]** to click here we'll have to go inside  
**[10:40:45]** routes product product page. CSX and you  
**[10:40:49]** we are using this info component both in  
**[10:40:51]** the preview model and in page so just go  
**[10:40:53]** find and find this info model which  
**[10:40:55]** should be in your components folder and  
**[10:40:58]** in here let's let's do this together so  
**[10:40:59]** const cart is we use cart from hooks use  
**[10:41:03]** cart like that and what we're going to  
**[10:41:06]** do is we're going to add const on add to  
**[10:41:09]** cart like this and let's just call card.  
**[10:41:12]** add item data like that and let's use  
**[10:41:16]** this button in this on  
**[10:41:19]** click there we go let's see now if I  
**[10:41:22]** click here there we go item has been  
**[10:41:24]** added to cart uh I'm going to remove it  
**[10:41:26]** from cart now and let's see if it works  
**[10:41:28]** from the preview model it does there we  
**[10:41:31]** go perfect  