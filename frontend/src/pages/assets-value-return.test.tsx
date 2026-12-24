import { beforeEach, describe, expect, it, vi } from 'vitest'
import { fireEvent, screen, waitFor } from '@testing-library/react'
import userEvent from '@testing-library/user-event'

import AssetsPage from '@/pages/assets'
import { renderWithProviders, t } from '@/test/utils'
import type { Asset } from '@/types'

const api = vi.hoisted(() => ({
  assets: {
    list: vi.fn(),
    portfolioTrend: vi.fn(),
    values: vi.fn(),
    valueTrend: vi.fn(),
    addValue: vi.fn(),
  },
  assetGroups: { list: vi.fn() },
  currencies: { list: vi.fn() },
  fxRates: { status: vi.fn() },
}))

vi.mock('@/lib/api', () => api)
vi.mock('@/hooks/use-display-locale', () => ({
  useDisplayLocale: () => 'en-US',
  useDateLocale: () => 'en-US',
}))
vi.mock('@/hooks/use-privacy-mode', () => ({
  usePrivacyMode: () => ({ mask: (value: string) => value, privacyMode: false }),
}))
vi.mock('@/hooks/use-timezone', () => ({ useEffectiveTimezone: () => 'UTC' }))
vi.mock('@/contexts/auth-context', () => ({
  useAuth: () => ({ user: { is_superuser: false, preferences: { currency_display: 'USD' } } }),
}))
vi.mock('@/contexts/workspace-context', () => ({
  useWorkspace: () => ({ canWrite: true }),
}))
vi.mock('@/contexts/collection-filter-context', () => ({
  useCollectionFilter: () => ({ activeWalletIds: null }),
}))
vi.mock('@/lib/page-chat-context', () => ({
  useRegisterPageChatContext: () => {},
}))

function asset(currency: string): Asset {
  return {
    id: 'asset-1',
    user_id: 'user-1',
    name: 'Holding',
    type: 'other',
    currency,
    units: null,
    valuation_method: 'manual',
    purchase_date: null,
    purchase_price: null,
    sell_date: null,
    sell_price: null,
    is_sold: false,
    growth_type: null,
    growth_rate: null,
    growth_frequency: null,
    growth_start_date: null,
    is_archived: false,
    position: 0,
    current_value: 100,
    current_value_primary: null,
    gain_loss: null,
    gain_loss_primary: null,
    value_count: 0,
    source: 'manual',
    connection_id: null,
    isin: null,
    maturity_date: null,
    group_id: null,
    ticker: null,
    ticker_exchange: null,
    last_price: null,
    last_price_at: null,
    logo_url: null,
    provider_value_date: null,
    average_price: null,
    total_invested: null,
    realized_gain: null,
    transaction_count: 0,
  }
}

beforeEach(() => {
  vi.clearAllMocks()
  api.assets.list.mockResolvedValue([asset('USD')])
  api.assets.portfolioTrend.mockResolvedValue({ assets: [], trend: [], total: 0 })
  api.assets.values.mockResolvedValue([
    { id: 'v2', asset_id: 'asset-1', amount: 110, date: '2026-02-01', source: 'manual', is_return: true },
    { id: 'v1', asset_id: 'asset-1', amount: 100, date: '2026-01-01', source: 'manual', is_return: false },
  ])
  api.assets.valueTrend.mockResolvedValue([])
  api.assets.addValue.mockResolvedValue({})
  api.assetGroups.list.mockResolvedValue([])
  api.currencies.list.mockResolvedValue([])
  api.fxRates.status.mockResolvedValue({ configured: false })
})

async function openHolding() {
  const user = userEvent.setup()
  renderWithProviders(<AssetsPage />)
  await user.click(await screen.findByText('Holding'))
  await screen.findByText(t('assets.valueHistory'))
  return user
}

describe('Typed values of a manual asset', () => {
  it('sends the return mark only when it is checked, and clears it after saving', async () => {
    const user = await openHolding()
    const mark = screen.getByRole('checkbox', { name: new RegExp(t('assets.valueIsReturn')) })

    fireEvent.change(screen.getByPlaceholderText('0.00'), { target: { value: '120' } })
    await user.click(mark)
    await user.click(screen.getByRole('button', { name: t('assets.addValue') }))
    await waitFor(() =>
      expect(api.assets.addValue).toHaveBeenLastCalledWith(
        'asset-1',
        expect.objectContaining({ amount: 120, is_return: true }),
      ),
    )
    await waitFor(() => expect(mark).not.toBeChecked())

    fireEvent.change(screen.getByPlaceholderText('0.00'), { target: { value: '150' } })
    await user.click(screen.getByRole('button', { name: t('assets.addValue') }))
    await waitFor(() =>
      expect(api.assets.addValue).toHaveBeenLastCalledWith(
        'asset-1',
        expect.objectContaining({ amount: 150, is_return: false }),
      ),
    )
  })

  it('labels the marked values in the history', async () => {
    await openHolding()

    expect(await screen.findAllByText(t('assets.valueReturnBadge'))).toHaveLength(1)
  })
})
