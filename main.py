from __future__ import annotations

from pathlib import Path

from nicegui import app, ui

from districts import DISTRICTS, STAT_LABELS, STATS, get_district
from state import (
    PASSWORD_REQUIREMENTS,
    apply_choice,
    approve_citizen,
    current_display_name,
    ensure_state,
    get_choice,
    is_logged_in,
    is_president,
    login_account,
    login_citizen,
    login_president,
    logout_session,
    mark_notifications_read,
    password_checklist,
    pending_citizens,
    reject_citizen,
    signup_citizen,
    unread_president_notifications,
    visited_count,
)
from theme import THEME_CSS

STATIC_DIR = Path(__file__).parent / "static"
FAVICON_PATH = STATIC_DIR / "favicon.ico"

app.add_static_files("/static", STATIC_DIR)


def apply_theme() -> None:
    ui.add_head_html(f"<style>{THEME_CSS}</style>")
    ui.add_head_html(
        '<link rel="icon" href="/static/favicon.ico?v=2" sizes="any" />'
        '<link rel="icon" type="image/png" href="/static/favicon-32.png?v=2" sizes="32x32" />'
        '<link rel="apple-touch-icon" href="/static/apple-touch-icon.png?v=2" />'
    )
    ui.query("body").classes("cp-body")
    ui.colors(
        primary="#2ec5ff",
        secondary="#f0a14a",
        accent="#f0a14a",
        dark="#0a1018",
        positive="#2ec5ff",
        negative="#ef4444",
        info="#8a9bb0",
        warning="#f0a14a",
    )


def render_stats() -> None:
    state = ensure_state()
    with ui.element("div").classes("cp-stats"):
        for key in STATS:
            with ui.element("span"):
                ui.label(STAT_LABELS[key]).classes("cp-stat-label")
                ui.label(str(state["stats"].get(key, 0))).classes("cp-stat-value")


def render_session_toolbar() -> None:
    def sign_out() -> None:
        logout_session()
        ui.navigate.to("/")

    with ui.element("div").classes("cp-citizen-toolbar"):
        name = current_display_name()
        if name:
            with ui.element("div").classes("cp-citizen-identity"):
                ui.label(name).classes("cp-citizen-name")
                if is_president():
                    ui.label("President").classes("cp-president-badge")
        if is_president():
            pending = len(pending_citizens())
            label = "President console"
            if pending:
                label = f"President console ({pending})"
            ui.link(label, "/president/console").classes("cp-president-link")
        ui.button("Log out", on_click=sign_out).classes("cp-btn-ghost cp-logout-btn")


def render_district_carousel() -> None:
    import html

    cards = []
    for district in DISTRICTS:
        name = html.escape(district.name)
        blurb = html.escape(district.blurb)
        cards.append(
            f'<article class="cp-district-card">'
            f'<h3 class="cp-district-name">{name}</h3>'
            f'<p class="cp-district-blurb">{blurb}</p>'
            f"</article>"
        )
    track_html = "".join(cards) * 2
    ui.html(
        f"""
        <div class="cp-district-carousel" aria-label="TECHNOPOLIS districts">
          <div class="cp-district-track" id="cp-district-carousel-track">{track_html}</div>
        </div>
        """,
        sanitize=False,
    )
    ui.run_javascript(
        """
        (() => {
          const start = () => {
            const track = document.getElementById('cp-district-carousel-track');
            if (!track || track.dataset.cpCarouselReady) return;
            track.dataset.cpCarouselReady = '1';
            track.style.animation = 'none';
            let offset = 0;
            const speed = 0.45;
            const tick = () => {
              offset += speed;
              const half = track.scrollWidth / 2;
              if (half > 0 && offset >= half) offset -= half;
              track.style.transform = 'translateX(' + (-offset) + 'px)';
              requestAnimationFrame(tick);
            };
            requestAnimationFrame(tick);
          };
          start();
          setTimeout(start, 100);
        })();
        """
    )


@ui.page("/")
def home_page() -> None:
    apply_theme()
    with ui.element("main").classes("cp-shell cp-hero"):
        ui.element("div").classes("cp-hero-photo")
        ui.element("div").classes("cp-hero-veil")
        with ui.element("div").classes("cp-hero-content"):
            ui.label("Digital Micronation").classes("cp-eyebrow")
            ui.label("TECHNOPOLIS").classes("cp-wordmark cp-wordmark-text")
            ui.label("Where Every Choice Builds Tomorrow").classes("cp-wordmark-motto")
            with ui.element("div").classes("cp-cta-row"):
                ui.link("Join TECHNOPOLIS", "/signup").classes("cp-btn-amber")
                ui.label("or").classes("cp-cta-or")
                ui.link("Log in", "/login").classes("cp-btn-ghost")

        with ui.element("section").classes("cp-about"):
            with ui.element("div").classes("cp-about-districts"):
                render_district_carousel()

            ui.label("The micronation").classes("cp-about-kicker")
            ui.label(
                "TECHNOPOLIS is a digital city-state where everyday choices shape culture, "
                "order, innovation, and energy across fourteen districts."
            ).classes("cp-about-lead")

            with ui.element("div").classes("cp-about-blocks"):
                with ui.element("div").classes("cp-about-block"):
                    ui.label("What it provides").classes("cp-about-heading")
                    ui.markdown(
                        "- A living **City Life** map you can explore district by district\n"
                        "- Civic choice scenes that leave a lasting mark on the city\n"
                        "- Citizenship under presidential review, so access stays intentional\n"
                        "- A shared public realm for play, learning, trade, and governance"
                    ).classes("cp-about-body")

                with ui.element("div").classes("cp-about-block"):
                    ui.label("The rules").classes("cp-about-heading")
                    ui.markdown(
                        "- One citizen identity per person; usernames are unique\n"
                        "- New joins require presidential approval before city access\n"
                        "- Choices are permanent for each activity — choose with care\n"
                        "- Respect other citizens, districts, and civic process\n"
                        "- No harassment, fraud, or attempts to bypass approval"
                    ).classes("cp-about-body")

                with ui.element("div").classes("cp-about-block"):
                    ui.label("What it includes").classes("cp-about-heading")
                    ui.markdown(
                        "- City vitality tracked through Culture, Order, Innovation, and Energy\n"
                        "- President console for citizenship approvals\n"
                        "- A motto that guides every action: "
                        "*Where Every Choice Builds Tomorrow*"
                    ).classes("cp-about-body")


@ui.page("/login")
def login_page() -> None:
    apply_theme()
    if is_logged_in():
        ui.navigate.to("/city")
        return

    with ui.element("main").classes("cp-shell cp-auth"):
        ui.element("div").classes("cp-auth-photo")
        ui.element("div").classes("cp-auth-veil")
        with ui.element("div").classes("cp-auth-panel"):
            ui.link("← Back", "/").classes("cp-auth-back")
            ui.label("Citizen & President access").classes("cp-kicker")
            ui.label("Log in").classes("cp-auth-title")
            ui.label(
                "Citizens enter after approval. The President signs in here too — no approval needed."
            ).classes("cp-auth-sub")

            username = ui.input("Username").classes("cp-auth-field").props("dark outlined dense")
            password = (
                ui.input("Password", password=True, password_toggle_button=True)
                .classes("cp-auth-field")
                .props("dark outlined dense")
            )
            error = ui.label("").classes("cp-auth-error")

            def submit() -> None:
                message = login_account(username.value or "", password.value or "")
                if message:
                    error.set_text(message)
                    return
                ui.navigate.to("/city")

            with ui.element("div").classes("cp-auth-actions"):
                ui.button("Log in", on_click=submit).classes("cp-btn-amber")
            with ui.element("p").classes("cp-auth-switch"):
                ui.label("New here? ")
                ui.link("Join TECHNOPOLIS", "/signup")
            with ui.element("p").classes("cp-auth-switch"):
                ui.link("President access", "/president/login")


@ui.page("/signup")
def signup_page() -> None:
    apply_theme()
    if is_logged_in():
        ui.navigate.to("/city")
        return

    with ui.element("main").classes("cp-shell cp-auth"):
        ui.element("div").classes("cp-auth-photo")
        ui.element("div").classes("cp-auth-veil")
        with ui.element("div").classes("cp-auth-panel"):
            ui.link("← Back", "/").classes("cp-auth-back")
            ui.label("Citizenship").classes("cp-kicker")
            ui.label("Join TECHNOPOLIS").classes("cp-auth-title")
            ui.label(
                "Submit a request. The President reviews every new citizen before city access."
            ).classes("cp-auth-sub")

            name = ui.input("Citizen name").classes("cp-auth-field").props("dark outlined dense")
            username = (
                ui.input("Username")
                .classes("cp-auth-field")
                .props('dark outlined dense hint="3–20 letters, numbers, or underscores"')
            )
            password = (
                ui.input("Password", password=True, password_toggle_button=True)
                .classes("cp-auth-field")
                .props("dark outlined dense")
            )
            confirm = (
                ui.input("Confirm password", password=True, password_toggle_button=True)
                .classes("cp-auth-field")
                .props("dark outlined dense")
            )
            ui.label(PASSWORD_REQUIREMENTS).classes("cp-auth-hint")
            checklist = ui.element("ul").classes("cp-pw-checklist")

            def refresh_checklist() -> None:
                checklist.clear()
                with checklist:
                    for label, ok in password_checklist(password.value or ""):
                        mark = "✓" if ok else "○"
                        row = ui.label(f"{mark} {label}").classes(
                            "cp-pw-ok" if ok else "cp-pw-missing"
                        )

            password.on_value_change(lambda _: refresh_checklist())
            refresh_checklist()

            error = ui.label("").classes("cp-auth-error")

            def submit() -> None:
                message = signup_citizen(
                    name.value or "",
                    username.value or "",
                    password.value or "",
                    confirm.value or "",
                )
                if message:
                    error.set_text(message)
                    return
                ui.navigate.to("/pending")

            with ui.element("div").classes("cp-auth-actions"):
                ui.button("Request citizenship", on_click=submit).classes("cp-btn-amber")
            with ui.element("p").classes("cp-auth-switch"):
                ui.label("Already approved? ")
                ui.link("Log in", "/login")


@ui.page("/pending")
def pending_page() -> None:
    apply_theme()
    with ui.element("main").classes("cp-shell cp-auth"):
        ui.element("div").classes("cp-auth-photo")
        ui.element("div").classes("cp-auth-veil")
        with ui.element("div").classes("cp-auth-panel"):
            ui.label("Under review").classes("cp-kicker")
            ui.label("Request received").classes("cp-auth-title")
            ui.label(
                "Your citizenship is awaiting presidential approval. "
                "You will be able to log in once it is approved."
            ).classes("cp-auth-sub")
            with ui.element("div").classes("cp-auth-actions"):
                ui.link("Back to home", "/").classes("cp-btn-ghost")
                ui.link("Go to log in", "/login").classes("cp-btn-amber")


@ui.page("/president/console")
def president_console_page() -> None:
    apply_theme()
    if not is_president():
        ui.navigate.to("/president/login")
        return

    unread = unread_president_notifications()
    if unread:
        mark_notifications_read()
        latest = unread[0]
        ui.notify(
            latest.get("message", "New citizenship request"),
            type="warning",
            position="top",
            timeout=8000,
        )
        ui.run_javascript(
            f"""
            if (window.Notification && Notification.permission === 'granted') {{
              new Notification('TECHNOPOLIS', {{ body: {latest.get("message", "New signup")!r} }});
            }} else if (window.Notification && Notification.permission !== 'denied') {{
              Notification.requestPermission();
            }}
            """
        )

    pending = pending_citizens()

    with ui.element("main").classes("cp-shell cp-admin"):
        with ui.element("header").classes("cp-admin-header"):
            with ui.element("div"):
                ui.label("President console").classes("cp-kicker")
                ui.label("Citizenship approvals").classes("cp-admin-title")
            with ui.element("div").classes("cp-admin-actions"):
                ui.label(f"{len(pending)} pending").classes("cp-admin-meta")
                ui.link("City overview", "/city").classes("cp-president-link")
                ui.link("Home", "/").classes("cp-president-link")
                ui.button(
                    "Log out",
                    on_click=lambda: (logout_session(), ui.navigate.to("/")),
                ).classes("cp-btn-ghost")

        board = ui.element("section").classes("cp-admin-board")

        def render_board() -> None:
            board.clear()
            rows = pending_citizens()
            with board:
                if not rows:
                    ui.label("No pending requests right now.").classes("cp-admin-empty")
                    return
                for row in rows:
                    with ui.element("article").classes("cp-admin-card"):
                        ui.label(row["name"]).classes("cp-admin-name")
                        ui.label(f"@{row['username']}").classes("cp-admin-email")
                        if row.get("requested_at"):
                            ui.label(f"Requested {row['requested_at']}").classes(
                                "cp-admin-time"
                            )
                        with ui.element("div").classes("cp-admin-card-actions"):
                            def make_approve(username: str):
                                def handler() -> None:
                                    approve_citizen(username)
                                    ui.notify(f"Approved @{username}", type="positive")
                                    render_board()

                                return handler

                            def make_reject(username: str):
                                def handler() -> None:
                                    reject_citizen(username)
                                    ui.notify(f"Rejected @{username}", type="negative")
                                    render_board()

                                return handler

                            ui.button(
                                "Approve", on_click=make_approve(row["username"])
                            ).classes("cp-btn-amber")
                            ui.button(
                                "Reject", on_click=make_reject(row["username"])
                            ).classes("cp-btn-ghost")

        render_board()

        def poll_new() -> None:
            fresh = unread_president_notifications()
            if not fresh:
                return
            mark_notifications_read()
            msg = fresh[0].get("message", "New citizenship request")
            ui.notify(msg, type="warning", position="top", timeout=8000)
            ui.run_javascript(
                f"""
                if (window.Notification && Notification.permission === 'granted') {{
                  new Notification('TECHNOPOLIS', {{ body: {msg!r} }});
                }}
                """
            )
            render_board()

        ui.timer(4.0, poll_new)


@ui.page("/admin")
def legacy_admin_page() -> None:
    ui.navigate.to("/president/console")


@ui.page("/admin/login")
def legacy_admin_login_page() -> None:
    ui.navigate.to("/president/login")


@ui.page("/president/login")
def president_login_page() -> None:
    apply_theme()
    if is_president():
        ui.navigate.to("/president/console")
        return

    with ui.element("main").classes("cp-shell cp-auth"):
        ui.element("div").classes("cp-auth-photo")
        ui.element("div").classes("cp-auth-veil")
        with ui.element("div").classes("cp-auth-panel"):
            ui.link("← Back", "/").classes("cp-auth-back")
            ui.label("Office of the President").classes("cp-kicker")
            ui.label("President access").classes("cp-auth-title")
            ui.label(
                "Separate from citizenship. Govern the micronation and review new citizens."
            ).classes("cp-auth-sub")

            username = ui.input("Username").classes("cp-auth-field").props("dark outlined dense")
            password = (
                ui.input("Password", password=True, password_toggle_button=True)
                .classes("cp-auth-field")
                .props("dark outlined dense")
            )
            error = ui.label("").classes("cp-auth-error")

            def submit() -> None:
                message = login_account(username.value or "", password.value or "")
                if message:
                    error.set_text(message)
                    return
                ui.navigate.to("/city")

            with ui.element("div").classes("cp-auth-actions"):
                ui.button("Enter as President", on_click=submit).classes("cp-btn-amber")
            with ui.element("p").classes("cp-auth-switch"):
                ui.label("Citizen? ")
                ui.link("Log in here", "/login")


@ui.page("/city")
def city_page() -> None:
    apply_theme()
    if not is_logged_in():
        ui.navigate.to("/login")
        return

    ensure_state()
    state = ensure_state()

    with ui.element("main").classes("cp-shell cp-city"):
        with ui.element("header").classes("cp-header"):
            with ui.element("div"):
                ui.link("TECHNOPOLIS", "/").classes("cp-brand-link")
                ui.label("Where Every Choice Builds Tomorrow").classes("cp-header-motto")
            with ui.element("div"):
                render_session_toolbar()
                render_stats()
                ui.label(
                    f"{visited_count()} / {len(DISTRICTS)} districts touched"
                ).classes("cp-visited")

        with ui.element("section").classes("cp-map-section"):
            ui.label("City Life").classes("cp-title")
            ui.label("Choose a district. Every visit leaves a mark.").classes("cp-subtitle")

            with ui.element("div").classes("cp-map"):
                ui.html(
                    """
                    <svg class="cp-arteries" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
                      <path d="M10 70 L40 45 L70 50 L90 35" />
                      <path d="M20 30 L45 40 L55 65 L80 75" />
                      <path d="M15 50 L50 30 L85 55" />
                    </svg>
                    """,
                    sanitize=False,
                )
                for district in DISTRICTS:
                    touched = district.id in state["completed"]
                    classes = "cp-hotspot touched" if touched else "cp-hotspot"
                    link = ui.link(target=f"/city/{district.id}").classes(classes)
                    link.style(f"left: {district.x}%; top: {district.y}%;")
                    with link:
                        ui.element("span").classes("cp-dot")
                        ui.label(district.name).classes("cp-hotspot-label")


@ui.page("/city/{district_id}")
def district_page(district_id: str) -> None:
    apply_theme()
    if not is_logged_in():
        ui.navigate.to("/login")
        return
    district = get_district(district_id)
    if district is None or not district.activities:
        with ui.element("main").classes("cp-shell cp-missing"):
            ui.label("District not found").classes("cp-title")
            ui.label("That sector is not on the TECHNOPOLIS map.").classes("cp-subtitle")
            ui.link("Back to city overview", "/city").classes("cp-btn-amber")
        return

    activity = district.activities[0]
    prior = get_choice(district.id, activity.id)
    choice_lookup = {c.id: c for c in activity.choices}

    with ui.element("main").classes("cp-shell cp-district"):
        with ui.element("header").classes("cp-district-header"):
            ui.link("← City overview", "/city").classes("cp-back")
            with ui.element("div").classes("cp-district-header-tools"):
                render_session_toolbar()
                render_stats()

        with ui.element("article").classes("cp-scene"):
            ui.label("District").classes("cp-kicker")
            ui.label(district.name).classes("cp-district-name")
            ui.label(district.blurb).classes("cp-blurb")
            ui.label(district.tone).classes("cp-tone")

            with ui.element("section").classes("cp-activity"):
                ui.label(activity.prompt).classes("cp-prompt")
                panel = ui.element("div")

                def show_outcome(choice_id: str, *, earlier: bool) -> None:
                    choice = choice_lookup[choice_id]
                    panel.clear()
                    with panel:
                        with ui.element("div").classes("cp-outcome"):
                            ui.label(
                                "Your earlier choice" if earlier else "Tomorrow shifts"
                            ).classes("cp-outcome-label")
                            ui.label(choice.label).classes("cp-outcome-choice")
                            ui.label(choice.outcome).classes("cp-outcome-text")
                            ui.link("Return to city overview", "/city").classes("cp-btn-amber")

                if prior:
                    show_outcome(prior, earlier=True)
                else:
                    with panel:
                        with ui.element("div").classes("cp-choices"):
                            for choice in activity.choices:
                                def make_handler(choice_id: str):
                                    def handler() -> None:
                                        selected = choice_lookup[choice_id]
                                        apply_choice(
                                            district.id,
                                            activity.id,
                                            selected.id,
                                            selected.delta,
                                        )
                                        show_outcome(selected.id, earlier=False)

                                    return handler

                                ui.button(choice.label, on_click=make_handler(choice.id)).classes(
                                    "cp-choice"
                                )


ui.run(
    title="TECHNOPOLIS — City Life",
    favicon=FAVICON_PATH,
    dark=True,
    storage_secret="cyberpolis-city-life-v1",
    reload=False,
)
