import type { RecurringTransaction, SalaryMonths } from '@/types'
import { PERIODS_PER_YEAR } from '@/lib/invoice-schedule-utils'

/** The frequencies only recurring transactions have, beside the ones they
 *  share with invoice schedules. Mirrors `goal_service.py`. */
const SALARY_PERIODS_PER_YEAR: Record<RecurringTransaction['frequency'], number> = {
  ...PERIODS_PER_YEAR,
  fourweekly: 13,
  biennial: 1 / 2,
  triennial: 1 / 3,
}

export const SALARY_MONTHS: SalaryMonths[] = [3, 6, 12]

/** Unrounded, so the target matches the server's months x monthly figure. */
export function monthlySalary(recurring: Pick<RecurringTransaction, 'amount' | 'frequency'>): number {
  return (Number(recurring.amount) * SALARY_PERIODS_PER_YEAR[recurring.frequency]) / 12
}

export function salaryTarget(
  recurring: Pick<RecurringTransaction, 'amount' | 'frequency'>,
  months: SalaryMonths,
): number {
  return Math.round(monthlySalary(recurring) * months * 100) / 100
}

/** Active recurring incomes a salary goal can follow. The goal being edited
 *  keeps its own salary in the list even if that recurring was paused. */
export function salaryCandidates(
  recurring: RecurringTransaction[],
  keepId: string | null = null,
): RecurringTransaction[] {
  return recurring.filter((r) => r.type === 'credit' && (r.is_active || r.id === keepId))
}

/** The income named like a salary, else the largest monthly income. */
export function defaultSalary(candidates: RecurringTransaction[]): RecurringTransaction | null {
  const named = candidates.find((r) => /sal[aá]ri/i.test(r.description))
  if (named) return named
  return candidates.reduce<RecurringTransaction | null>(
    (best, r) => (best && monthlySalary(best) >= monthlySalary(r) ? best : r),
    null,
  )
}
