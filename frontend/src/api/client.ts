import type {
  AssistantAskResponse,
  AssistantStatusResponse,
  AuthTokenResponse,
  CalendarEvent,
  Category,
  ChecklistItem,
  ChecklistTemplate,
  DestinationDetail,
  DestinationSummary,
  ExpenseSummary,
  GalleryItem,
  KnowledgeSearchResult,
  Trip,
  TripExpense,
  TripMember,
  User,
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? '';
const TOKEN_STORAGE_KEY = 'mahayatra_access_token';

export function getStoredToken(): string | null {
  try {
    return localStorage.getItem(TOKEN_STORAGE_KEY);
  } catch {
    return null;
  }
}

export function setStoredToken(token: string | null): void {
  try {
    if (token) {
      localStorage.setItem(TOKEN_STORAGE_KEY, token);
    } else {
      localStorage.removeItem(TOKEN_STORAGE_KEY);
    }
  } catch {
    // Ignore storage errors in restricted contexts
  }
}

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const token = getStoredToken();
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(token ? { Authorization: `Bearer ${token}` } : {}),
    ...((options?.headers as Record<string, string>) || {}),
  };

  const res = await fetch(`${API_BASE_URL}${url}`, {
    ...options,
    credentials: 'include',
    headers,
  });
  if (!res.ok) {
    if (res.status === 401) {
      setStoredToken(null);
    }
    const errBody = await res.json().catch(() => ({}));
    throw new Error(errBody.detail || `Request failed (${res.status})`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  // Authentication
  login: (identifier: string, password: string) =>
    request<AuthTokenResponse>('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ identifier, password }),
    }),
  register: (payload: { email: string; username: string; full_name: string; password: string }) =>
    request<AuthTokenResponse>('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
  getMe: () => request<User>('/api/auth/me'),
  logout: () => request<{ message: string }>('/api/auth/logout', { method: 'POST' }),
  // Destinations
  getCategories: () => request<Category[]>('/api/destinations/categories'),
  getFilterOptions: () => request<{ regions: string[]; districts: string[] }>('/api/destinations/filters'),
  getDestinations: (params?: { q?: string; category_id?: string; region?: string; district?: string; month?: number }) => {
    const sp = new URLSearchParams();
    if (params?.q) sp.set('q', params.q);
    if (params?.category_id) sp.set('category_id', params.category_id);
    if (params?.region) sp.set('region', params.region);
    if (params?.district) sp.set('district', params.district);
    if (params?.month) sp.set('month', String(params.month));
    const qs = sp.toString();
    return request<DestinationSummary[]>(`/api/destinations${qs ? `?${qs}` : ''}`);
  },
  getDestinationDetail: (id: string) => request<DestinationDetail>(`/api/destinations/${id}`),

  // Trips & Smart Planner
  previewTrip: (payload: Record<string, unknown>) =>
    request<{
      end_date: string;
      distance_estimate_km: number;
      distance_source: string;
      itinerary_items: Trip['itinerary_items'];
      budget: NonNullable<Trip['budget']>;
    }>('/api/trips/preview', { method: 'POST', body: JSON.stringify(payload) }),
  createTrip: (payload: Record<string, unknown>) =>
    request<Trip>('/api/trips', { method: 'POST', body: JSON.stringify(payload) }),
  getTrips: (status = '') => request<Trip[]>(`/api/trips${status ? `?status=${status}` : ''}`),
  getTrip: (id: string) => request<Trip>(`/api/trips/${id}`),
  updateTrip: (id: string, payload: Record<string, unknown>) =>
    request<Trip>(`/api/trips/${id}`, { method: 'PUT', body: JSON.stringify(payload) }),
  regenerateTrip: (id: string) => request<Trip>(`/api/trips/${id}/regenerate`, { method: 'POST' }),
  duplicateTrip: (id: string) => request<Trip>(`/api/trips/${id}/duplicate`, { method: 'POST' }),
  deleteTrip: (id: string) => request<{ deleted: boolean }>(`/api/trips/${id}`, { method: 'DELETE' }),

  // Expenses & Group Splitter
  getMembers: (tripId: string) => request<TripMember[]>(`/api/trips/${tripId}/members`),
  addMember: (tripId: string, payload: { name: string; email_or_phone?: string }) =>
    request<TripMember>(`/api/trips/${tripId}/members`, { method: 'POST', body: JSON.stringify(payload) }),
  deleteMember: (tripId: string, memberId: string) =>
    request<{ deleted: boolean }>(`/api/trips/${tripId}/members/${memberId}`, { method: 'DELETE' }),
  getExpenses: (tripId: string) => request<TripExpense[]>(`/api/trips/${tripId}/expenses`),
  createExpense: (tripId: string, payload: Record<string, unknown>) =>
    request<TripExpense>(`/api/trips/${tripId}/expenses`, { method: 'POST', body: JSON.stringify(payload) }),
  deleteExpense: (tripId: string, expenseId: string) =>
    request<{ deleted: boolean }>(`/api/trips/${tripId}/expenses/${expenseId}`, { method: 'DELETE' }),
  getExpenseSummary: (tripId: string) => request<ExpenseSummary>(`/api/trips/${tripId}/expenses/summary`),
  recordSettlement: (tripId: string, payload: Record<string, unknown>) =>
    request(`/api/trips/${tripId}/settlements`, { method: 'POST', body: JSON.stringify(payload) }),

  // Checklists
  getChecklistTemplates: () =>
    request<{ templates: ChecklistTemplate[]; categories: Array<{ id: string; name: string }> }>('/api/checklists/templates'),
  getTripChecklist: (tripId: string) => request<ChecklistItem[]>(`/api/checklists/trip/${tripId}`),
  attachChecklistTemplate: (tripId: string, templateId: string) =>
    request<ChecklistItem[]>(`/api/checklists/trip/${tripId}/attach-template?template_id=${encodeURIComponent(templateId)}`, {
      method: 'POST',
    }),
  addChecklistItem: (tripId: string, payload: { category: string; title: string }) =>
    request<ChecklistItem>(`/api/checklists/trip/${tripId}/items`, { method: 'POST', body: JSON.stringify(payload) }),
  toggleChecklistItem: (itemId: string, is_completed: boolean) =>
    request<ChecklistItem>(`/api/checklists/items/${itemId}`, {
      method: 'PATCH',
      body: JSON.stringify({ is_completed }),
    }),
  deleteChecklistItem: (itemId: string) =>
    request<{ deleted: boolean }>(`/api/checklists/items/${itemId}`, { method: 'DELETE' }),

  // Calendar
  getCalendarEvents: (month = '') =>
    request<{ events: CalendarEvent[]; total: number }>(`/api/calendar/events${month ? `?month=${month}` : ''}`),

  // Gallery
  getGallery: (params?: { category_id?: string; verified_only?: boolean }) => {
    const sp = new URLSearchParams();
    if (params?.category_id) sp.set('category_id', params.category_id);
    if (params?.verified_only) sp.set('verified_only', 'true');
    const qs = sp.toString();
    return request<{ items: GalleryItem[]; total: number }>(`/api/gallery${qs ? `?${qs}` : ''}`);
  },

  // Knowledge RAG Search & AI Assistant
  searchKnowledge: (q: string, top_k = 5) =>
    request<{ mode: string; results: KnowledgeSearchResult[] }>(
      `/api/knowledge/search?q=${encodeURIComponent(q)}&top_k=${top_k}`
    ),
  getAssistantStatus: () => request<AssistantStatusResponse>('/api/assistant/status'),
  askAssistant: (payload: { question: string; top_k?: number; category?: string; destination_id?: string }) =>
    request<AssistantAskResponse>('/api/assistant/ask', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  // PDF Download URL & Authenticated Download Helper
  getTripPdfUrl: (tripId: string) =>
    `${API_BASE_URL}/api/reports/trip/${tripId}/pdf`,
  downloadTripPdf: async (tripId: string, title = 'Trip_Report') => {
    const token = getStoredToken();
    const res = await fetch(`${API_BASE_URL}/api/reports/trip/${tripId}/pdf`, {
      credentials: 'include',
      headers: token ? { Authorization: `Bearer ${token}` } : {},
    });
    if (!res.ok) {
      const errBody = await res.json().catch(() => ({}));
      throw new Error(errBody.detail || `Failed to download PDF (${res.status})`);
    }
    const blob = await res.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `MahaYatra_${title.replace(/\s+/g, '_')}.pdf`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.URL.revokeObjectURL(url);
  },
};
