const header = document.querySelector("body > header");
const list = header?.querySelector("ul");

if (header && list) {
    const button = document.createElement("button");
    button.type = "button";
    button.setAttribute("aria-label", "Menu");
    button.setAttribute("aria-expanded", "false");
    list.id = "site-navigation";
    button.setAttribute("aria-controls", list.id);

    const icon = document.createElement("span");
    icon.className = "menu-icon";
    icon.setAttribute("aria-hidden", "true");
    button.append(icon);

    const isOpen = () => button.getAttribute("aria-expanded") === "true";
    const setOpen = (open) => button.setAttribute("aria-expanded", String(open));

    button.addEventListener("click", () => setOpen(!isOpen()));
    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape" && isOpen()) {
            setOpen(false);
            button.focus();
        }
    });
    document.addEventListener("click", (event) => {
        if (isOpen() && !list.contains(event.target) && !button.contains(event.target)) {
            setOpen(false);
        }
    });
    header.append(button);
}
