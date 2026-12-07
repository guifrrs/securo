import { screen, waitFor } from '@testing-library/react'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { renderWithProviders, t } from '@/test/utils'

const api = vi.hoisted(() => ({
  getConnectToken: vi.fn(),
  getReconnectToken: vi.fn(),
  handleCallback: vi.fn(),
  sync: vi.fn(),
  toastSuccess: vi.fn(),
  toastWarning: vi.fn(),
  toastError: vi.fn(),
}))

vi.mock('@/lib/api', () => ({
  connections: {
    getConnectToken: api.getConnectToken,
    getReconnectToken: api.getReconnectToken,
    handleCallback: api.handleCallback,
    sync: api.sync,
  },
}))

vi.mock('sonner', () => ({
  toast: {
    success: api.toastSuccess,
    warning: api.toastWarning,
    error: api.toastError,
  },
}))

vi.mock('react-pluggy-connect', () => ({
  PluggyConnect: ({ onSuccess }: { onSuccess: (data: { item: { id: string } }) => void }) => (
    <button type="button" onClick={() => onSuccess({ item: { id: 'item-1' } })}>
      Complete Pluggy
    </button>
  ),
}))

import { BankConnectDialog } from './bank-connect-dialog'

describe('BankConnectDialog reconnect sync timeout', () => {
  beforeEach(() => {
    vi.clearAllMocks()
    api.getConnectToken.mockResolvedValue('tok-connect')
    api.getReconnectToken.mockResolvedValue('tok-1')
    api.handleCallback.mockResolvedValue({ id: 'conn-1', status: 'active' })
  })

  it('warns of a timeout when post-reconnect sync returns 504', async () => {
    api.sync.mockRejectedValue(
      Object.assign(new Error('Request failed with status code 504'), {
        isAxiosError: true,
        response: { status: 504, data: '<html>504 Gateway Time-out</html>' },
      }),
    )
    const onClose = vi.fn()
    const { user } = renderWithProviders(
      <BankConnectDialog open onClose={onClose} reconnectConnectionId="conn-1" updateItemId="item-1" />,
    )

    await user.click(await screen.findByRole('button', { name: 'Complete Pluggy' }))

    await waitFor(() => expect(api.toastWarning).toHaveBeenCalledWith(t('accounts.syncTimedOut')))
    expect(api.toastError).not.toHaveBeenCalled()
    expect(onClose).toHaveBeenCalled()
  })

  it('still reports a connection error when post-reconnect sync fails with 500', async () => {
    api.sync.mockRejectedValue(
      Object.assign(new Error('Request failed with status code 500'), {
        isAxiosError: true,
        response: { status: 500, data: { detail: 'Sync failed' } },
      }),
    )
    const onClose = vi.fn()
    const { user } = renderWithProviders(
      <BankConnectDialog open onClose={onClose} reconnectConnectionId="conn-1" updateItemId="item-1" />,
    )

    await user.click(await screen.findByRole('button', { name: 'Complete Pluggy' }))

    await waitFor(() => expect(api.toastError).toHaveBeenCalledWith(t('accounts.connectError')))
    expect(api.toastWarning).not.toHaveBeenCalled()
    expect(onClose).toHaveBeenCalled()
  })
})
