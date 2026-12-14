package blnk

// Phase 2A R09 synthetic AP matching tests (researcher-written, not part of Blnk). Synthetic data only.
import (
	"fmt"
	"testing"
	"time"

	"github.com/blnkfinance/blnk/model"
)

func rule(c ...model.MatchingCriteria) []model.MatchingRule { return []model.MatchingRule{{RuleID: "r", Criteria: c}} }

func TestAPSynthetic(t *testing.T) {
	s := &Blnk{}
	d0 := time.Date(2026, 11, 3, 0, 0, 0, 0, time.UTC)
	amt0 := model.MatchingCriteria{Field: "amount", Operator: "equals", AllowableDrift: 0}
	refEq := model.MatchingCriteria{Field: "reference", Operator: "equals"}
	refC := func(d float64) model.MatchingCriteria { return model.MatchingCriteria{Field: "reference", Operator: "contains", AllowableDrift: d} }
	date2d := model.MatchingCriteria{Field: "date", Operator: "equals", AllowableDrift: 2 * 86400}
	cur := model.MatchingCriteria{Field: "currency", Operator: "equals"}
	cases := []struct {
		id, name string
		ext, in model.Transaction
		rules   []model.MatchingRule
	}{
		{"R09-B01", "1:1 exact amount+reference", model.Transaction{Amount: 1320.00, Reference: "INV-1001", CreatedAt: d0}, model.Transaction{Amount: 1320.00, Reference: "INV-1001", CreatedAt: d0}, rule(amt0, refEq)},
		{"R09-B02", "amount off by 0.01, drift 0", model.Transaction{Amount: 1320.01, Reference: "INV-1001"}, model.Transaction{Amount: 1320.00, Reference: "INV-1001"}, rule(amt0, refEq)},
		{"R09-B03", "bank narrative contains invoice no. (contains, drift 0)", model.Transaction{Amount: 550, Reference: "ACME PTY LTD INV-1002"}, model.Transaction{Amount: 550, Reference: "INV-1002"}, rule(amt0, refC(0))},
		{"R09-B04", "transposed invoice no. INV-1001 vs INV-1010, drift 20%", model.Transaction{Amount: 550, Reference: "INV-1010"}, model.Transaction{Amount: 550, Reference: "INV-1001"}, rule(amt0, refC(20))},
		{"R09-B05", "transposed invoice no., drift 30%", model.Transaction{Amount: 550, Reference: "INV-1010"}, model.Transaction{Amount: 550, Reference: "INV-1001"}, rule(amt0, refC(30))},
		{"R09-B06", "EMPTY bank reference with contains operator", model.Transaction{Amount: 550, Reference: ""}, model.Transaction{Amount: 550, Reference: "INV-1003"}, rule(amt0, refC(0))},
		{"R09-B07", "date within 2-day window", model.Transaction{Amount: 99, CreatedAt: d0.Add(36 * time.Hour)}, model.Transaction{Amount: 99, CreatedAt: d0}, rule(amt0, date2d)},
		{"R09-B08", "date outside 2-day window", model.Transaction{Amount: 99, CreatedAt: d0.Add(72 * time.Hour)}, model.Transaction{Amount: 99, CreatedAt: d0}, rule(amt0, date2d)},
		{"R09-B09", "batch debit 3000 vs group total (1000+1200+800)", model.Transaction{Amount: 3000, Reference: "BATCH 2026-11-03"}, model.Transaction{Amount: 3000, Reference: "BATCH 2026-11-03"}, rule(amt0)},
		{"R09-B10", "group currency MIXED vs AUD", model.Transaction{Amount: 10, Currency: "AUD"}, model.Transaction{Amount: 10, Currency: "MIXED"}, rule(amt0, cur)},
		{"R09-B11", "different supplier, same amount, amount-only rule", model.Transaction{Amount: 880, Reference: "SUPPLIER B"}, model.Transaction{Amount: 880, Reference: "SUPPLIER A INV-77"}, rule(amt0)},
		{"R09-B12", "amount drift 0.01 means 1% (fraction) not 0.01%", model.Transaction{Amount: 1010}, model.Transaction{Amount: 1000}, rule(model.MatchingCriteria{Field: "amount", Operator: "equals", AllowableDrift: 0.01})},
	}
	for _, c := range cases {
		ext := c.ext
		fmt.Printf("RESULT|%s|%s|%v\n", c.id, c.name, s.matchesRules(&ext, c.in, c.rules))
	}
}
