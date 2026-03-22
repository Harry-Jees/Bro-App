STYLESHEET = """
    QMainWindow, QWidget {
        background-color: transparent;
        color: #12304F;
    }

    QLabel {
        color: #1F2937;
        font-weight: 500;
    }

    QLabel[muted="true"] {
        color: #55708D;
    }

    QLineEdit {
        background-color: rgba(255, 255, 255, 0.94);
        border: 1px solid rgba(191, 219, 254, 0.92);
        border-radius: 18px;
        padding: 13px 16px;
        color: #0F172A;
        font-size: 14px;
        font-weight: 500;
    }

    QLineEdit:focus {
        background-color: #FFFFFF;
        border: 1px solid #60A5FA;
    }

    QPushButton {
        background-color: #2563EB;
        color: #FFFFFF;
        border: none;
        border-radius: 18px;
        font-weight: 700;
        padding: 12px 26px;
        font-size: 14px;
    }

    QPushButton:hover {
        background-color: #1D4ED8;
    }

    QPushButton:pressed {
        background-color: #1E40AF;
    }

    QWidget#glassCard {
        background-color: rgba(255, 255, 255, 0.82);
        border: 1px solid rgba(255, 255, 255, 0.76);
        border-radius: 34px;
    }

    QWidget#artCard {
        background-color: rgba(255, 255, 255, 0.56);
        border: 1px solid rgba(255, 255, 255, 0.72);
        border-radius: 42px;
    }

    QWidget#softPanel {
        background-color: rgba(255, 255, 255, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.78);
        border-radius: 26px;
    }

    QLabel[eyebrow="true"] {
        background-color: rgba(255, 255, 255, 0.78);
        color: #1D4ED8;
        border: 1px solid rgba(191, 219, 254, 0.95);
        border-radius: 14px;
        padding: 6px 12px;
        font-weight: 700;
    }

    QLabel[section="true"] {
        color: #334155;
        font-weight: 600;
    }

    QLabel[status="error"] {
        background-color: rgba(254, 226, 226, 0.88);
        color: #B91C1C;
        border: 1px solid rgba(252, 165, 165, 0.9);
        border-radius: 14px;
        padding: 10px 12px;
    }

    QLabel[status="success"] {
        background-color: rgba(220, 252, 231, 0.9);
        color: #166534;
        border: 1px solid rgba(134, 239, 172, 0.9);
        border-radius: 14px;
        padding: 10px 12px;
    }

    QPushButton[variant="secondary"] {
        background-color: rgba(255, 255, 255, 0.84);
        color: #1D4ED8;
        border: 1px solid #BFDBFE;
    }

    QPushButton[variant="secondary"]:hover {
        background-color: #DCEEFF;
    }

    QPushButton[variant="secondary"]:pressed {
        background-color: #BFDBFE;
    }

    QPushButton[variant="choice"] {
        background-color: rgba(255, 255, 255, 0.84);
        color: #1E3A8A;
        border: 1px solid rgba(191, 219, 254, 0.95);
    }

    QPushButton[variant="choice"]:hover {
        background-color: #E8F2FF;
    }

    QPushButton[variant="choice"][selected="true"] {
        background-color: #2563EB;
        color: #FFFFFF;
        border: 1px solid #2563EB;
    }
"""
