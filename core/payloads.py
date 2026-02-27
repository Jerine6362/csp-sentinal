def get_payloads():
    return {
        "inline_script": """
            var script = document.createElement('script');
            script.innerHTML = "window.CSP_BYPASS=true;";
            document.body.appendChild(script);
        """,
        "event_handler": """
            var img = document.createElement('img');
            img.setAttribute("src", "x");
            img.setAttribute("onerror", "window.CSP_BYPASS=true;");
            document.body.appendChild(img);
        """
    }
