import frappe
from frappe.boot import get_app_rail_host_map
from frappe.desk.doctype.dock.dock import get_app_dock, resolve_app_dock
from frappe.tests import IntegrationTestCase


class TestVersion16Integration(IntegrationTestCase):
	def test_required_apps_are_installed(self):
		installed_apps = frappe.get_installed_apps()

		self.assertIn("erpnext", installed_apps)
		self.assertIn("hrms", installed_apps)

	def test_piece_rate_workspace_is_available(self):
		self.assertTrue(frappe.db.exists("Workspace", "Casual Piece Rate"))

	def test_piece_rate_pay_mounts_on_frappe_hr_dock(self):
		self.assertEqual(get_app_rail_host_map().get("nl_piece_rate_pay"), "hrms")

		piece_rate_rows = get_app_dock("nl_piece_rate_pay")
		self.assertEqual(len(piece_rate_rows), 1)
		self.assertEqual(piece_rate_rows[0]["link_type"], "Workspace")
		self.assertEqual(piece_rate_rows[0]["link_to"], "Casual Piece Rate")

		hrms_destinations = {(row["link_type"], row["link_to"]) for row in resolve_app_dock("hrms")}
		self.assertIn(("Workspace", "Casual Piece Rate"), hrms_destinations)

	def test_companion_does_not_claim_an_apps_screen_tile(self):
		self.assertFalse(frappe.get_hooks("add_to_apps_screen", app_name="nl_piece_rate_pay"))
