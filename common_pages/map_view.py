from pathlib import Path

import customtkinter as ctk
from PIL import Image, ImageTk

from design.templates.theme import BORDER_LIGHT, PRIMARY, ROLE_COLOURS, TEXT_LIGHT, TEXT_MUTED


CITY_LOCATIONS = {
    "Metroville": [
        {"name": "Hospital", "x": 120, "y": 100},
        {"name": "Mall", "x": 300, "y": 80},
        {"name": "Park", "x": 450, "y": 150},
        {"name": "Apartments", "x": 200, "y": 250},
        {"name": "Grocery Shop", "x": 380, "y": 280},
        {"name": "House", "x": 100, "y": 350},
        {"name": "ATM", "x": 500, "y": 320},
        {"name": "Hotel", "x": 250, "y": 400},
        {"name": "Restaurant", "x": 420, "y": 420},
        {"name": "Colony", "x": 150, "y": 480},
    ],
    "Greenwood": [
        {"name": "Hospital", "x": 80, "y": 120},
        {"name": "Mall", "x": 260, "y": 60},
        {"name": "Park", "x": 420, "y": 130},
        {"name": "Apartments", "x": 170, "y": 230},
        {"name": "Grocery Shop", "x": 350, "y": 260},
        {"name": "House", "x": 90, "y": 370},
        {"name": "ATM", "x": 470, "y": 300},
        {"name": "Hotel", "x": 230, "y": 380},
        {"name": "Restaurant", "x": 400, "y": 440},
        {"name": "Colony", "x": 130, "y": 500},
    ],
    "Gateway City": [
        {"name": "Hospital", "x": 150, "y": 90},
        {"name": "Mall", "x": 330, "y": 110},
        {"name": "Park", "x": 480, "y": 170},
        {"name": "Apartments", "x": 220, "y": 270},
        {"name": "Grocery Shop", "x": 400, "y": 300},
        {"name": "House", "x": 110, "y": 330},
        {"name": "ATM", "x": 520, "y": 340},
        {"name": "Hotel", "x": 270, "y": 410},
        {"name": "Restaurant", "x": 440, "y": 450},
        {"name": "Colony", "x": 160, "y": 490},
    ],
}


class MapView(ctk.CTkFrame):
    """Map widget with clickable markers that returns selected location name."""

    def __init__(self, master, city="Metroville", role="buddy", on_select=None, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.city = city if city in CITY_LOCATIONS else "Metroville"
        self.role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        self.on_select = on_select
        self.selected_location = None
        self._marker_map = {}
        self._selection_ring = None
        self._map_image_ref = None

        ctk.CTkLabel(
            self,
            text=f"Map - {self.city.replace('_', ' ').title()}",
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w", padx=10, pady=(10, 5))

        self.canvas = ctk.CTkCanvas(
            self,
            width=600,
            height=550,
            bg="#F7F7F8",
            highlightthickness=0,
        )
        self.canvas.pack(padx=10, pady=10)

        self._render_map_background()
        self._render_markers()

    def _render_map_background(self):
        image_path = Path(__file__).resolve().parents[1] / "assets" / "city_map.png"
        if image_path.exists():
            try:
                image = Image.open(image_path).convert("RGB").resize((600, 550))
                self._map_image_ref = ImageTk.PhotoImage(image)
                self.canvas.create_image(0, 0, anchor="nw", image=self._map_image_ref)
                return
            except Exception:
                pass

        self.canvas.configure(bg="#F1F3F5")
        for x in range(0, 601, 60):
            self.canvas.create_line(x, 0, x, 550, fill="#D9DDE3", dash=(2, 4))
        for y in range(0, 551, 55):
            self.canvas.create_line(0, y, 600, y, fill="#D9DDE3", dash=(2, 4))
        self.canvas.create_text(
            300,
            20,
            text="city_map.png not found - fallback grid",
            fill=TEXT_MUTED[0],
            font=("Segoe UI", 11),
        )

    def _render_markers(self):
        for location in CITY_LOCATIONS[self.city]:
            x = location["x"]
            y = location["y"]
            name = location["name"]
            marker = self.canvas.create_oval(
                x - 8,
                y - 8,
                x + 8,
                y + 8,
                fill="#9CA3AF",
                outline="#FFFFFF",
                width=2,
            )
            label = self.canvas.create_text(
                x,
                y + 18,
                text=name,
                fill=TEXT_LIGHT[0],
                font=("Segoe UI", 9),
            )
            self._marker_map[name] = (marker, x, y)
            self.canvas.tag_bind(marker, "<Button-1>", lambda _e, n=name: self._select(n))
            self.canvas.tag_bind(label, "<Button-1>", lambda _e, n=name: self._select(n))

    def _select(self, location_name):
        for marker_id, _x, _y in self._marker_map.values():
            self.canvas.itemconfig(marker_id, fill="#AAAAAA", outline="#FFFFFF")

        marker_id, x, y = self._marker_map[location_name]
        self.canvas.itemconfig(marker_id, fill=self.role_color, outline=self.role_color)
        if self._selection_ring:
            self.canvas.delete(self._selection_ring)
        self._selection_ring = self.canvas.create_oval(
            x - 12,
            y - 12,
            x + 12,
            y + 12,
            outline=self.role_color,
            width=2,
        )
        self.canvas.tag_lower(self._selection_ring, marker_id)

        self.selected_location = location_name
        if self.on_select:
            self.on_select(location_name)
