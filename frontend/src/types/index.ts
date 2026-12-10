export interface Category {
  id: string;
  slug: string;
  name: string;
  description: string;
}

export interface OfficialSource {
  id: string;
  organisation_name: string;
  website_title: string;
  description: string;
  url: string;
  source_type: string;
  verification_status: string;
  last_checked: string;
}

export interface Attraction {
  id: number;
  name: string;
  activity_type: string;
  recommended_hours: number;
  description: string;
}

export interface DestinationImage {
  id: number;
  title: string;
  image_url: string;
  source_url: string;
  attribution: string;
  license: string;
  category_id: string;
  is_fallback: number;
}

export interface EntryFeeInfo {
  fee_policy?: string;
  verification_status?: string;
  indian_adult_inr?: number;
  foreign_adult_inr?: number;
  children_under_15?: string;
  notes?: string;
  applicable_as_of?: string;
}

export interface DestinationSummary {
  id: string;
  name: string;
  category_id: string;
  category_name: string;
  district: string;
  region: string;
  nearest_hub: string;
  approx_hub_distance_km: number;
  tagline: string;
  peak_season: string;
  best_months: number[];
  entry_fee: EntryFeeInfo;
  tags: string[];
  primary_image: DestinationImage | null;
}

export interface DestinationDetail extends DestinationSummary {
  overview: string;
  history_summary: string;
  cultural_significance: string;
  facilities: string[];
  local_info: {
    nearest_railhead?: string;
    nearest_airport?: string;
    local_transport?: string;
    languages?: string[];
  };
  travel_tips: string[];
  restrictions: string[];
  seasonal_guidance: {
    summer?: string;
    monsoon?: string;
    winter?: string;
  };
  festivals: string[];
  attractions: Attraction[];
  images: DestinationImage[];
  official_sources: OfficialSource[];
}

export interface ItineraryItem {
  id?: number;
  day_number: number;
  order_index: number;
  destination_id: string;
  destination_name?: string;
  title: string;
  activity_type: string;
  time_slot: string;
  duration_hours: number;
  notes: string;
}

export interface BudgetBreakdown {
  transportation_inr: number;
  accommodation_inr: number;
  food_inr: number;
  entry_fees_inr: number;
  activities_inr: number;
  miscellaneous_inr: number;
  total_estimated_inr: number;
  per_person_inr: number;
  actual_spent_inr: number;
  remaining_budget_inr: number;
  breakdown_metadata: {
    preference_tier?: string;
    travel_mode?: string;
    distance_km?: number;
    distance_source?: string;
    nights?: number;
    rooms_estimated?: number;
    transport_detail?: {
      intercity_transport_inr: number;
      local_transport_inr: number;
    };
    pocket_friendly_analysis?: {
      available_budget_inr: number;
      is_within_budget: boolean;
      shortfall_inr: number;
      insufficiency_reason: string;
      affordable_alternatives: Array<{
        title: string;
        estimated_total_inr: number;
        per_person_inr: number;
        savings_inr: number;
        fits_budget: boolean;
        description: string;
      }>;
      recommendations: string[];
    };
    entry_fee_verification?: {
      verified_sites: Array<{
        destination_id: string;
        destination_name: string;
        indian_adult_inr: number;
        total_for_group_inr: number;
        notes: string;
      }>;
      unverified_sites: Array<{
        destination_id: string;
        destination_name: string;
        fee_policy: string;
        notes: string;
      }>;
      warning: string;
    };
    estimation_status?: Record<string, string>;
  };
}

export interface TripDestination {
  destination_id: string;
  name: string;
  district: string;
  category_id: string;
  order_index: number;
}

export interface Trip {
  id: string;
  title: string;
  starting_location: string;
  start_date: string;
  end_date: string;
  duration_days: number;
  travellers_count: number;
  travel_mode: string;
  preference_tier: string;
  interests: string[];
  available_budget_inr: number;
  distance_estimate_km: number;
  status: string;
  notes: string;
  created_at: string;
  updated_at: string;
  destinations: TripDestination[];
  itinerary_items: ItineraryItem[];
  budget: BudgetBreakdown | null;
}

export interface TripMember {
  id: string;
  trip_id: string;
  name: string;
  email_or_phone: string;
}

export interface ExpenseShare {
  member_id: string;
  member_name: string;
  share_amount_inr: number;
}

export interface TripExpense {
  id: string;
  trip_id: string;
  title: string;
  category_id: string;
  amount_inr: number;
  paid_by_member_id: string;
  paid_by_name: string;
  split_method: string;
  expense_date: string;
  notes: string;
  created_at: string;
  shares: ExpenseShare[];
}

export interface ExpenseSummary {
  trip_id: string;
  total_actual_spent_inr: number;
  total_estimated_budget_inr: number;
  variance_inr: number;
  category_comparison: Array<{
    category_id: string;
    label: string;
    estimated_inr: number;
    actual_inr: number;
    variance_inr: number;
  }>;
  member_balances: Array<{
    member_id: string;
    member_name: string;
    total_paid_inr: number;
    total_share_inr: number;
    settlement_net_inr: number;
    net_balance_inr: number;
  }>;
  suggested_settlements: Array<{
    from_member_id: string;
    from_member_name: string;
    to_member_id: string;
    to_member_name: string;
    amount_inr: number;
  }>;
  recorded_settlements: Array<{
    id: string;
    trip_id: string;
    from_member_id: string;
    from_member_name: string;
    to_member_id: string;
    to_member_name: string;
    amount_inr: number;
    settled_date: string;
    notes: string;
  }>;
}

export interface ChecklistItem {
  id: string;
  trip_id: string;
  category: string;
  title: string;
  is_completed: boolean;
  is_custom: boolean;
  template_id: string;
  order_index: number;
}

export interface ChecklistTemplate {
  id: string;
  name: string;
  description: string;
  applicable_categories: string[];
}

export interface CalendarEvent {
  trip_id: string;
  title: string;
  start_date: string;
  end_date: string;
  duration_days: number;
  starting_location: string;
  travellers_count: number;
  destinations: string[];
  event_type: 'upcoming' | 'active' | 'past';
  has_overlap: boolean;
  overlapping_trip_ids: string[];
}

export interface GalleryItem {
  id: number;
  destination_id: string;
  destination_name: string;
  district: string;
  category_id: string;
  category_name: string;
  title: string;
  image_url: string;
  source_url: string;
  attribution: string;
  license: string;
  is_fallback: boolean;
}

export interface KnowledgeSearchResult {
  id: string;
  destination_id: string;
  title: string;
  category: string;
  snippet: string;
  score: number;
}

export interface User {
  id: string;
  email: string;
  username: string;
  full_name: string;
  role: 'admin' | 'user' | string;
  is_active: boolean;
  is_demo: boolean;
  created_at: string;
}

export interface AuthTokenResponse {
  access_token: string;
  token_type: string;
  expires_in: number;
  user: User;
}

export interface DemoAccountInfo {
  id: string;
  email: string;
  username: string;
  full_name: string;
  role: string;
}

export interface AssistantSourceChunk {
  chunk_id: string;
  doc_id: string;
  destination_id: string;
  title: string;
  category: string;
  chunk_index: number;
  total_chunks: number;
  source: string;
  snippet: string;
  score: number;
}

export interface AssistantAskResponse {
  question: string;
  answer: string;
  sources: AssistantSourceChunk[];
  mode: string;
  llm_used: boolean;
  model: string | null;
  fallback_reason: string | null;
  workflow_steps: string[];
}

export interface AssistantStatusResponse {
  rag_mode: string;
  documents_count: number;
  chunks_count: number;
  langchain_enabled: boolean;
  langgraph_enabled: boolean;
  ollama: {
    available: boolean;
    base_url: string;
    configured_model: string;
    model_ready: boolean;
  };
}
