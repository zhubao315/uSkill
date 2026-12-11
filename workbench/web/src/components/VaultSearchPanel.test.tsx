import { render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi, beforeEach } from 'vitest';
import { VaultSearchPanel } from './VaultSearchPanel';
import { api } from '../api/client';

vi.mock('../api/client', async () => {
  const actual = await vi.importActual<typeof import('../api/client')>('../api/client');
  return { ...actual, api: { ...actual.api, vaultSearch: vi.fn() } };
});

const vaultSearch = vi.mocked(api.vaultSearch);

describe('VaultSearchPanel', () => {
  beforeEach(() => {
    vaultSearch.mockReset();
  });

  it('stays hidden for queries shorter than 2 chars', () => {
    const { container } = render(<VaultSearchPanel query="a" />);
    expect(container.querySelector('section.panel')).toBeNull();
    expect(vaultSearch).not.toHaveBeenCalled();
  });

  it('renders ranked hits with match reasons', async () => {
    vaultSearch.mockResolvedValue({
      query: '知识管理',
      hits: [
        {
          path: 's8/uskill-x',
          name: 'uskill-x',
          title: '知识管理系统',
          category: 's8',
          score: 6.01,
          matched_by: 'fts',
          snippet: '知识管理系统 …',
        },
      ],
    });
    render(<VaultSearchPanel query="知识管理" />);
    await waitFor(
      () => {
        expect(screen.getByText('知识管理系统')).toBeTruthy();
      },
      { timeout: 3000 },
    );
    expect(screen.getByText(/FTS 全文匹配/)).toBeTruthy();
    expect(screen.getByText(/docs\/skills-from-vault\/s8\/uskill-x/)).toBeTruthy();
  });

  it('shows an honest error message when the request fails', async () => {
    vaultSearch.mockRejectedValue(new Error('index missing'));
    render(<VaultSearchPanel query="检索" />);
    await waitFor(
      () => {
        expect(screen.getByRole('alert').textContent).toContain('index missing');
      },
      { timeout: 3000 },
    );
  });
});