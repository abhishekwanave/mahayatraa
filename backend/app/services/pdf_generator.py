"""ReportLab PDF Travel Report Generator service."""

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from sqlalchemy.orm import Session

from app.config import settings
from app.models import OfficialSource, Trip
from app.services.expense_splitter import compute_expense_summary


def generate_trip_pdf(db: Session, trip: Trip) -> Path:
    """Generate a structured A4 PDF Travel Dossier from actual saved trip data."""
    out_path = settings.REPORTS_DIR / f"mahayatra_report_{trip.id}.pdf"

    doc = SimpleDocTemplate(
        str(out_path),
        pagesize=A4,
        rightMargin=16 * mm,
        leftMargin=16 * mm,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "MahaTitle",
        parent=styles["Heading1"],
        fontSize=18,
        textColor=colors.HexColor("#9A3412"),
        spaceAfter=6,
    )
    h2_style = ParagraphStyle(
        "MahaH2",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.HexColor("#1E3A5F"),
        spaceBefore=12,
        spaceAfter=6,
    )
    body_style = ParagraphStyle(
        "MahaBody",
        parent=styles["Normal"],
        fontSize=9.5,
        leading=13,
    )
    small_style = ParagraphStyle(
        "MahaSmall",
        parent=styles["Normal"],
        fontSize=8.5,
        textColor=colors.HexColor("#475569"),
        leading=11,
    )

    elements = []

    # 1. Cover & Trip Summary
    elements.append(Paragraph(f"MahaYatra Travel Report: {trip.title}", title_style))
    elements.append(Paragraph("Maharashtra Tourism Discovery & Smart Trip Planning Platform", small_style))
    elements.append(Spacer(1, 8))

    dest_names = ", ".join(td.destination.name for td in trip.destinations)
    summary_data = [
        ["Starting Location", trip.starting_location, "Travel Dates", f"{trip.start_date} to {trip.end_date}"],
        ["Duration", f"{trip.duration_days} Day(s)", "Travellers", str(trip.travellers_count)],
        ["Travel Mode", trip.travel_mode.replace("_", " ").title(), "Preference Tier", trip.preference_tier.title()],
        ["Destinations", dest_names or "None", "Status", trip.status.title()],
    ]
    summary_table = Table(summary_data, colWidths=[32 * mm, 56 * mm, 30 * mm, 58 * mm])
    summary_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#FFF7ED")),
                ("BACKGROUND", (2, 0), (2, -1), colors.HexColor("#FFF7ED")),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("PADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    elements.append(summary_table)

    # 2. Day-wise Itinerary
    elements.append(Paragraph("Day-Wise Itinerary", h2_style))
    if trip.itinerary_items:
        itin_rows = [["Day", "Slot", "Activity / Attraction", "Duration", "Notes"]]
        for item in trip.itinerary_items:
            itin_rows.append(
                [
                    f"Day {item.day_number}",
                    item.time_slot,
                    Paragraph(f"<b>{item.title}</b>", body_style),
                    f"{item.duration_hours:.1f} hrs",
                    Paragraph(item.notes[:160], small_style),
                ]
            )
        itin_table = Table(itin_rows, colWidths=[16 * mm, 22 * mm, 54 * mm, 18 * mm, 66 * mm], repeatRows=1)
        itin_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A5F")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 4),
                ]
            )
        )
        elements.append(itin_table)
    else:
        elements.append(Paragraph("No itinerary items saved for this trip.", body_style))

    # 3. Destination Overview & Official Sources
    elements.append(Paragraph("Destination Information & Official References", h2_style))
    all_source_ids: set[str] = set()
    for td in trip.destinations:
        d = td.destination
        elements.append(Paragraph(f"<b>{d.name}</b> ({d.district}, {d.region}) — Peak Season: {d.peak_season}", body_style))
        elements.append(Paragraph(d.overview, small_style))
        ef = d.entry_fee_json or {}
        if ef.get("verification_status") == "verified":
            fee_txt = f"Verified Entry Fee: INR {ef.get('indian_adult_inr')} (Indian adult). {ef.get('notes', '')}"
        else:
            fee_txt = f"Entry Fee: Unverified ({ef.get('notes', 'Check official portal')})"
        elements.append(Paragraph(fee_txt, small_style))
        elements.append(Spacer(1, 4))
        for sid in d.source_ids_json or []:
            all_source_ids.add(sid)

    # 4. Estimated Budget & Actual Expense Summary
    elements.append(Paragraph("Estimated Budget vs Actual Expense Summary", h2_style))
    expense_summary = compute_expense_summary(db, trip)
    budget_rows = [["Category", "Estimated (INR)", "Actual Spent (INR)", "Variance (INR)"]]
    for row in expense_summary["category_comparison"]:
        budget_rows.append(
            [
                row["label"],
                f"INR {row['estimated_inr']:,.2f}",
                f"INR {row['actual_inr']:,.2f}",
                f"INR {row['variance_inr']:,.2f}",
            ]
        )
    budget_rows.append(
        [
            "TOTAL",
            f"INR {expense_summary['total_estimated_budget_inr']:,.2f}",
            f"INR {expense_summary['total_actual_spent_inr']:,.2f}",
            f"INR {expense_summary['variance_inr']:,.2f}",
        ]
    )
    b_table = Table(budget_rows, colWidths=[56 * mm, 40 * mm, 40 * mm, 40 * mm], repeatRows=1)
    b_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#9A3412")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#F1F5F9")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
                ("PADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    elements.append(b_table)
    if trip.budget:
        elements.append(Spacer(1, 4))
        elements.append(
            Paragraph(
                f"Estimated Per-Person Cost: INR {trip.budget.per_person_inr:,.2f} (for {trip.travellers_count} traveller(s)).",
                small_style,
            )
        )

    # 5. Group Expense Balances (if members exist)
    if expense_summary["member_balances"]:
        elements.append(Paragraph("Group Expense Summary", h2_style))
        g_rows = [["Member", "Paid (INR)", "Share (INR)", "Net Balance (INR)"]]
        for mb in expense_summary["member_balances"]:
            g_rows.append(
                [
                    mb["member_name"],
                    f"INR {mb['total_paid_inr']:,.2f}",
                    f"INR {mb['total_share_inr']:,.2f}",
                    f"INR {mb['net_balance_inr']:,.2f}",
                ]
            )
        g_table = Table(g_rows, colWidths=[56 * mm, 40 * mm, 40 * mm, 40 * mm], repeatRows=1)
        g_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E3A5F")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("FONTSIZE", (0, 0), (-1, -1), 8.5),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CBD5E1")),
                    ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
                    ("PADDING", (0, 0), (-1, -1), 4),
                ]
            )
        )
        elements.append(g_table)

        if expense_summary["suggested_settlements"]:
            elements.append(Spacer(1, 4))
            for s in expense_summary["suggested_settlements"]:
                elements.append(
                    Paragraph(
                        f"Suggested Settlement: {s['from_member_name']} -> {s['to_member_name']}: INR {s['amount_inr']:,.2f}",
                        body_style,
                    )
                )

    # 6. Official Source References
    if all_source_ids:
        elements.append(Paragraph("Verified Official Source References", h2_style))
        sources = db.query(OfficialSource).filter(OfficialSource.id.in_(list(all_source_ids))).all()
        for src in sources:
            elements.append(
                Paragraph(
                    f"• <b>{src.organisation_name}</b> — {src.website_title}: {src.url} (Status: {src.verification_status})",
                    small_style,
                )
            )

    def _draw_footer(canvas, doc_obj):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.HexColor("#64748B"))
        canvas.line(16 * mm, 13 * mm, A4[0] - 16 * mm, 13 * mm)
        canvas.drawString(
            16 * mm,
            8.5 * mm,
            "MahaYatra Travel Dossier — Verified official fees distinguished from planning estimates",
        )
        canvas.drawRightString(A4[0] - 16 * mm, 8.5 * mm, f"Page {canvas.getPageNumber()}")
        canvas.restoreState()

    doc.build(elements, onFirstPage=_draw_footer, onLaterPages=_draw_footer)
    return out_path
