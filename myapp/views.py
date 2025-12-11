from django.shortcuts import render
from .utils.accesare import Accesare
from django.http import HttpResponse
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from myapp.models import Drink, DrinkIngredient


def home(request):
    return render(request, "home.html", {"name": "Andre"})

def info(request):
    return render(request, "info.html")



def log_view(request):
    accesari = Accesare.toate_accesarile[:]

    ultimele = request.GET.get("ultimele")
    accesari_param = request.GET.get("accesari")
    iduri_param = request.GET.getlist("iduri")
    dubluri = request.GET.get("dubluri", "false").lower() == "true"
    tabel = request.GET.get("tabel")

    output = []


    if ultimele is not None:
        if not ultimele.isdigit():
            return render(request, "log.html", {
                "error": "Parametrul 'ultimele' trebuie să fie număr."
            })

        n = int(ultimele)

        if n < len(accesari):
            accesari = accesari[-n:]
        else:
            k = len(accesari)
            output.append(f"Exista doar {k} accesari fata de {n} accesari cerute")

  
    if iduri_param:
        id_lista = []
        for group in iduri_param:
            for val in group.split(","):
                if val.isdigit():
                    v = int(val)
                    if dubluri or v not in id_lista:
                        id_lista.append(v)

        accesari = [a for a in accesari if a.id in id_lista]


    if accesari_param == "nr":
        output.append(f"Număr total accesări în sesiune: {len(Accesare.toate_accesarile)}")


    if accesari_param == "detalii":
        detalii = [f"{a.data()} - {a.url()}" for a in accesari]
        return render(request, "log.html", {
            "accesari": accesari,
            "detalii": detalii,
            "output": output,
        })


    tabel_data = None
    coloane = []

    if tabel:
        if tabel == "tot":
            coloane = ["id", "ip_client", "url", "data"]
        else:
            coloane = tabel.split(",")

        tabel_data = []
        for a in accesari:
            row = []
            for col in coloane:
                val = getattr(a, col) if col != "url" else a.url()
                row.append(val)
            tabel_data.append(row)


    counter = {}
    for a in Accesare.toate_accesarile:
        p = a.pagina()
        counter[p] = counter.get(p, 0) + 1

    min_page = max_page = None
    if counter:
        min_page = min(counter, key=counter.get)
        max_page = max(counter, key=counter.get)

    return render(request, "log.html", {
        "accesari": accesari,
        "output": output,
        "tabel": tabel,
        "coloane": coloane,
        "tabel_data": tabel_data,
        "min_page": min_page,
        "max_page": max_page,
    })


def menu_view(request):
    drinks = Drink.objects.all().order_by("name")

    paginator = Paginator(drinks, 10)  # 10 băuturi per pagină
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    # pentru fiecare drink calculăm alcool total și volum
    drink_data = []
    for drink in page_obj:
        ingredients = DrinkIngredient.objects.filter(drink=drink).select_related("ingredient")

        total_ml = sum(i.amount for i in ingredients if i.ingredient.unit == "ml")
        total_alcohol = sum(
            (i.amount * (i.ingredient.alcohol_percentage or 0) / 100)
            for i in ingredients if i.ingredient.unit == "ml"
        )
        alcohol_percentage = (total_alcohol / total_ml * 100) if total_ml > 0 else 0

        drink_data.append({
            "drink": drink,
            "ingredients": ingredients,
            "total_ml": round(total_ml, 1),
            "alcohol_percentage": round(alcohol_percentage, 1),
        })

    return render(request, "menu.html", {
        "page_obj": page_obj,
        "drink_data": drink_data,
    })


def drink_detail(request, pk):
    drink = get_object_or_404(Drink, pk=pk)
    ingredients = DrinkIngredient.objects.filter(drink=drink).select_related("ingredient")

    return render(request, "drink_detail.html", {
        "drink": drink,
        "ingredients": ingredients,
    })



from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.utils import timezone
import secrets
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.conf import settings
from .models import CustomUser

from .forms import RegisterForm, LoginForm

from .forms import RegisterForm


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)


            user.cod = secrets.token_urlsafe(16)
            user.email_confirmat = False
            user.save()


            context = {
                "username": user.username,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "cod": user.cod,
            }


            html_message = render_to_string("email_confirmare.html", context)


            email = EmailMessage(
                subject="Confirmă-ți adresa de email - Project Sumatra",
                body=html_message,
                from_email=settings.EMAIL_HOST_USER,
                to=[user.email],
            )
            email.content_subtype = "html"   # spunem că emailul e HTML
            email.send()  # TRIMITERE EMAIL

            # Afișăm pagina de succes
            return render(
                request,
                "register_success.html",
                {"email": user.email}
            )

    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


from django.utils import timezone
from django.core.mail import mail_admins
from datetime import timedelta
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from .forms import LoginForm
from .models import CustomUser


def get_client_ip(request):
    # simplu, suficient pentru proiect
    return request.META.get("REMOTE_ADDR")


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            remember = form.cleaned_data["remember_me"]

            user = authenticate(request, username=username, password=password)

            if user is not None:
                # blocare dacă nu are email confirmat
                if not user.email_confirmat:
                    form.add_error(None, "Trebuie să îți confirmi emailul înainte de a te loga.")
                    return render(request, "login.html", {"form": form})

                login(request, user)

                # remember me
                if remember:
                    request.session.set_expiry(86400)  # 1 zi
                else:
                    request.session.set_expiry(0)      # până la închiderea browserului

                # poți seta user_data în sesiune dacă vrei
                request.session["user_data"] = {
                    "username": user.username,
                    "email": user.email,
                    "phone": user.phone,
                    "birthday": str(user.birthday) if user.birthday else "",
                    "drinker_type": user.drinker_type,
                    "gender": user.gender,
                    "relation": user.relation_to_owner,
                }

                # resetăm istoricul de eșecuri la login
                request.session["failed_logins"] = []

                return redirect("profile")

            # --- LOGIN EȘUAT: tratăm securitatea aici ---
            ip = get_client_ip(request)
            now = timezone.now()
            window = now - timedelta(minutes=2)

            failed_logins = request.session.get("failed_logins", [])

            # păstrăm doar încercările din ultimele 2 minute
            failed_logins = [
                item for item in failed_logins
                if timezone.datetime.fromisoformat(item["time"]) > window
            ]

            # adăugăm noua încercare eșuată
            failed_logins.append({
                "time": now.isoformat(),
                "username": username,
                "ip": ip,
            })

            # salvăm în sesiune
            request.session["failed_logins"] = failed_logins

            # numărăm câte eșecuri au fost pentru acest username în fereastra de 2 minute
            count_for_user = sum(1 for item in failed_logins if item["username"] == username)

            if count_for_user >= 3:
                subject = "Logari suspecte"
                text_message = (
                    f"Au fost detectate {count_for_user} încercări eșuate de logare "
                    f"în mai puțin de 2 minute.\n"
                    f"Username: {username}\n"
                    f"IP: {ip}"
                )
                html_message = f"""
                    <h1 style="color:red;">{subject}</h1>
                    <p>Au fost detectate <strong>{count_for_user}</strong> încercări eșuate de logare
                    în mai puțin de 2 minute.</p>
                    <p><strong>Username:</strong> {username}<br>
                    <strong>IP:</strong> {ip}</p>
                """

                mail_admins(subject, text_message, html_message=html_message)

            # mesaj generic pentru user
            form.add_error(None, "Username sau parolă incorectă.")
    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("profile")


def profile_view(request):
    user_data = request.session.get("user_data")

    return render(request, "profile.html", {
        "user": request.user,
        "user_data": user_data
    })

def confirma_email(request, cod):
    try:
        user = CustomUser.objects.get(cod=cod)
        user.email_confirmat = True
        user.cod = None
        user.save()
        return HttpResponse("<h2>Email confirmat! Acum te poți loga.</h2>")
    except CustomUser.DoesNotExist:
        return HttpResponse("<h2>Cod invalid!</h2>")
    

