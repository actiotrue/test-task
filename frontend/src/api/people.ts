import type { PeopleRead, PeoplesPagination } from '@/client'
import api from './axiosConfig'

export const getPeoplesPaginated = async (
  cursor: string | null,
  limit: number = 10,
): Promise<PeoplesPagination> => {
  const response = await api.get<PeoplesPagination>('/peoples/paginated', {
    params: { cursor, limit },
  })
  return response.data
}

export const getPeopleById = async (peopleId: number): Promise<PeopleRead> => {
  const response = await api.get<PeopleRead>(`/peoples/${peopleId}`)
  return response.data
}

export const fetchExternalPeoples = async (count: number): Promise<PeopleRead[]> => {
  const response = await api.post<PeopleRead[]>('/peoples/fetch', { count: count })
  return response.data
}

export const getRandomPerson = async (): Promise<PeopleRead> => {
  const response = await api.get<PeopleRead>('/peoples/random')
  return response.data
}
