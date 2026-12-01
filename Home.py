import os
import sys

APP_ROOT = os.path.dirname(os.path.abspath(__file__))
if APP_ROOT not in sys.path:
    sys.path.insert(0, APP_ROOT)

import streamlit as st

from py.auth import require_user


st.set_page_config(
    page_title="FinnHabit",
    page_icon=os.path.join(APP_ROOT, "static", "finnhabit-icon-512.png"),
    layout="wide",
)

st.html(
    """
    <script>
    (() => {
      const title = "FinnHabit";
      const assetRoot = "/app/static/";
      const iconVersion = "2";
      document.title = title;

      const setLink = (id, rel, href, type) => {
        let link = document.getElementById(id);
        if (!link) {
          link = document.createElement("link");
          link.id = id;
          document.head.appendChild(link);
        }
        link.rel = rel;
        link.href = href;
        if (type) link.type = type;
      };
      const setMeta = (name, content) => {
        let meta = document.querySelector(`meta[name="${name}"]`);
        if (!meta) {
          meta = document.createElement("meta");
          meta.name = name;
          document.head.appendChild(meta);
        }
        meta.content = content;
      };

      setLink(
        "finnhabit-apple-touch-icon",
        "apple-touch-icon",
        `${assetRoot}finnhabit-icon-180.png?v=${iconVersion}`,
        "image/png"
      );
      setLink(
        "finnhabit-favicon",
        "icon",
        `${assetRoot}finnhabit-icon-192.png?v=${iconVersion}`,
        "image/png"
      );
      setLink(
        "finnhabit-manifest",
        "manifest",
        `${assetRoot}site.webmanifest?v=${iconVersion}`,
        "application/manifest+json"
      );
      setMeta("apple-mobile-web-app-title", title);
      setMeta("mobile-web-app-capable", "yes");
      setMeta("theme-color", "#0D1E37");
    })();
    </script>
    """,
    unsafe_allow_javascript=True,
)

user = getattr(st, "user", None)
is_logged_in = bool(getattr(user, "is_logged_in", False)) if user is not None else False

page = st.navigation(
    [
        st.Page(
            "app_pages/dashboard.py",
            title="Today",
            icon=":material/today:",
            default=True,
        ),
        st.Page(
            "app_pages/habits.py",
            title="Habits",
            icon=":material/checklist:",
        ),
        st.Page(
            "app_pages/check_in.py",
            title="Check-in",
            icon=":material/check_circle:",
        ),
        st.Page(
            "app_pages/progress.py",
            title="Progress",
            icon=":material/monitoring:",
        ),
    ],
    position="top" if is_logged_in else "hidden",
)
require_user()
page.run()
