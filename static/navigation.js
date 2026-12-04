/*
 * Smooth same-site navigation for the Flask portfolio.
 *
 * Instead of asking the browser to load a new document for every internal
 * page, fetch the next page and replace only <main>. The browser therefore
 * keeps the current dark page, stylesheet and navigation shell on screen.
 */
(() => {
    "use strict";

    const mainSelector = "main";
    let navigationInProgress = false;

    function updateActiveNavigation(pathname) {
        document.querySelectorAll(".site-nav a[href]").forEach((link) => {
            const url = new URL(link.href, window.location.origin);
            const active = url.origin === window.location.origin &&
                url.pathname.replace(/\/+$/, "") === pathname.replace(/\/+$/, "");

            link.classList.toggle("active", active);
            if (active) {
                link.setAttribute("aria-current", "page");
            } else {
                link.removeAttribute("aria-current");
            }
        });
    }

    async function navigate(url, addHistory = true) {
        if (navigationInProgress) return;

        const destination = new URL(url, window.location.href);

        // Only handle normal same-origin page navigation.
        if (destination.origin !== window.location.origin ||
            destination.pathname.startsWith("/static/")) {
            window.location.assign(destination.href);
            return;
        }

        if (addHistory && destination.href === window.location.href) return;

        navigationInProgress = true;
        document.documentElement.classList.add("is-navigating");

        try {
            const response = await fetch(destination.href, {
                headers: { "X-Requested-With": "fetch" },
                credentials: "same-origin"
            });

            if (!response.ok) {
                throw new Error(`Navigation failed: ${response.status}`);
            }

            const html = await response.text();
            const nextDocument = new DOMParser().parseFromString(html, "text/html");
            const nextMain = nextDocument.querySelector(mainSelector);
            const currentMain = document.querySelector(mainSelector);

            if (!nextMain || !currentMain) {
                throw new Error("The destination page does not contain <main>.");
            }

            currentMain.replaceWith(nextMain);
            document.title = nextDocument.title || document.title;

            if (addHistory) {
                history.pushState({ portfolioPage: true }, "", destination.href);
            }

            updateActiveNavigation(destination.pathname);
            window.scrollTo({ top: 0, behavior: "instant" });

            // Close the mobile Bootstrap menu after choosing a page.
            const navMenu = document.getElementById("mainNav");
            if (navMenu && navMenu.classList.contains("show") &&
                window.bootstrap?.Collapse) {
                window.bootstrap.Collapse.getOrCreateInstance(navMenu).hide();
            }
        } catch (error) {
            // Preserve normal browser navigation as a reliable fallback.
            console.warn("Smooth navigation unavailable; using normal navigation.", error);
            window.location.assign(destination.href);
        } finally {
            navigationInProgress = false;
            document.documentElement.classList.remove("is-navigating");
        }
    }

    document.addEventListener("click", (event) => {
        if (event.defaultPrevented || event.button !== 0 ||
            event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) {
            return;
        }

        const link = event.target.closest("a[href]");
        if (!link || link.hasAttribute("download") ||
            (link.target && link.target !== "_self") ||
            link.hasAttribute("data-no-spa")) {
            return;
        }

        const url = new URL(link.href, window.location.href);
        if (url.origin !== window.location.origin ||
            url.pathname.startsWith("/static/") ||
            (url.pathname === window.location.pathname &&
             url.search === window.location.search &&
             url.hash)) {
            return;
        }

        // Do not intercept links that only jump to an anchor on this page.
        if (url.pathname === window.location.pathname &&
            url.search === window.location.search && url.hash) {
            return;
        }

        event.preventDefault();
        navigate(url.href);
    });

    window.addEventListener("popstate", () => {
        navigate(window.location.href, false);
    });

    updateActiveNavigation(window.location.pathname);
})();
